#!/usr/bin/env python3
"""Conservative drift check for 1966 timeline full-file overrides.

The separated 1966 timeline submod carries several full-file overrides.  Those
files intentionally differ from core, but any future core-only fix in a duplicated
section can be masked by the submod unless the override is refreshed too.

This tool is read-only.  It compares current core files with their timeline
counterparts and, when a base git ref is available, checks whether core hunks
changed since that ref are also represented in the timeline override.  In
reverse mode, it checks whether changed timeline override hunks look generic and
therefore may need to be ported back to core.
"""

from __future__ import annotations

import argparse
import difflib
import re
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

from lib_1966_campaign import DECISIONS, recap_decisions, validate_recap_decisions
from lib_1966_parser import ScriptError, member, parse_script, scalar, unique_definitions

DEFAULT_CORE_ROOT = "TGC"
DEFAULT_TIMELINE_ROOT = "TGC_Timeline_1966"
MANIFEST_PATH = Path("TGC_Timeline_1966/docs/manifest_1966_timeline.md")
TEXT_OVERRIDE_SUFFIXES = (".txt", ".lua", ".gui", ".gfx")

# Minimum explicit watchlist requested for full override / carrier drift checks.
WATCHED_RELATIVE_PATHS = [
    "common/buildings.txt",
    "inventions/navy_inventions.txt",
    "technologies/army_tech.txt",
    "technologies/commerce_tech.txt",
    "technologies/culture_tech.txt",
    "technologies/industry_tech.txt",
    "technologies/navy_tech.txt",
    "interface/buildings.gfx",
    "interface/buildunit.gui",
    "interface/combat.gfx",
    "interface/country_military.gfx",
    "interface/country_technology.gui",
    "interface/province_interface.gfx",
    "interface/ships.gfx",
    "interface/unitpanel.gfx",
]

# Tokens that make a difference plausibly timeline-specific.  This is deliberately
# broad and only downgrades diagnostics to INFO; uncertain lines remain WARN.
TIMELINE_HINT_RE = re.compile(
    r"1966|1936|submarine|aircraftcarrier|carrier|supercarrier|unit_folder|"
    r"unit_strip|naval_combat|level\s*=\s*[78]|end_date|option_end_game|"
    r"The World in 1966|NEW_[a-z]+_inventions",
    re.IGNORECASE,
)

HUNK_RE = re.compile(r"^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@")

NOISE_RE = re.compile(r"^[\s{}\[\](),;]*$|^\s*#")


@dataclass
class Diagnostic:
    severity: str
    relpath: str
    message: str
    samples: list[str] = field(default_factory=list)


def run_git(args: list[str], check: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        # Match read_text_lines and preserve legacy bytes from Git diffs.
        encoding="latin-1",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=check,
    )


def git_ref_exists(ref: str) -> bool:
    result = run_git(["rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"])
    return result.returncode == 0


def normalize_line(line: str) -> str:
    return " ".join(line.strip().split())


def is_substantive(line: str) -> bool:
    return bool(normalize_line(line)) and not NOISE_RE.match(line)


def is_timeline_line(line: str) -> bool:
    return bool(TIMELINE_HINT_RE.search(line))


def timeline_recap_lines(relpath: str, core_lines: list[str], timeline_lines: list[str]) -> set[str]:
    """Allow differences only after both recap carriers match their full contracts."""
    if relpath != DECISIONS:
        return set()
    try:
        for lines, timeline in ((core_lines, False), (timeline_lines, True)):
            doc = parse_script("\n".join(lines), file=relpath)
            validate_recap_decisions(recap_decisions(doc.definitions), timeline=timeline)
    except ValueError:
        return set()
    return set(map(normalize_line, timeline_lines)) - set(map(normalize_line, core_lines))


# 06-U: each strip includes the unbuilt frame. Never exempt the same
# numbers on another building, sprite, or line in the same diff.
UNIVERSITY_FIELDS = {
    "common/buildings.txt": ("max_level", "6", "8"),
    "interface/province_interface.gfx": ("noOfFrames", "7", "9"),
}


def university_transition(relpath, core, before, after):
    """Return old/new line numbers only for the approved Timeline expansion."""
    if relpath not in UNIVERSITY_FIELDS:
        return None
    field, original, expanded = UNIVERSITY_FIELDS[relpath]

    def position(lines, expected):
        roots = parse_script("\n".join(lines), file=relpath).definitions
        if field == "max_level":
            node, = [n for n in roots if n.key == "university"]
            if scalar(node, "type") != "university":
                return None
        else:
            node, = [n for root in roots if root.keyword == "spritetypes"
                     for n in root.children if n.keyword == "spritetype"
                     and scalar(n, "name") == "GFX_province_university_strip"]
        entry = member(node, field, required=True)
        line = entry.start.line
        if normalize_line(lines[line - 1]) == f"{field} = {expected}" and scalar(node, field) == expected:
            return line
        return None

    try:
        old = position(before, original)
        new = position(after, expanded)
        if old and new and position(core, original):
            return old, new
    except ValueError:
        pass  # Missing, duplicate or malformed definitions get the normal drift checks.
    return None


def railroad_transition(core, before, after):
    """07-D05: match only the three railroad assignments in the approved transition."""
    fields = ("max_level", "infrastructure", "movement_cost")

    def positions(lines, expected):
        roots = parse_script("\n".join(lines), file="common/buildings.txt").definitions
        rail, = [n for n in roots if n.key == "railroad"]
        if scalar(rail, "type") != "infrastructure":
            raise ValueError("unexpected railroad type")
        result = set()
        for field, value in zip(fields, expected):
            line = member(rail, field, required=True).start.line
            if scalar(rail, field) != value or normalize_line(lines[line - 1]) != f"{field} = {value}":
                raise ValueError("unexpected railroad assignment")
            result.add(line)
        return result

    try:
        positions(core, ("6", "0.16", "-0.05"))
        return positions(before, ("8", "0.16", "-0.05")), positions(after, ("10", "0.142", "-0.044"))
    except ValueError:
        return None  # Leave unrelated, partial or ambiguous changes to ordinary drift checks.


def read_text_lines(path: Path) -> list[str]:
    data = path.read_bytes()
    # Victoria 2 mod files in this repo are mostly ASCII/Windows-1252 compatible;
    # latin-1 keeps the check lossless enough for line comparison without writes.
    # Git hunk line numbers count LF, including in files containing CP1252 0x85.
    return data.decode("latin-1").replace("\r\n", "\n").removesuffix("\n").split("\n")


def parse_manifest_override_paths(manifest: Path, timeline_root: str, core_root: str) -> set[str]:
    """Return relative paths from manifest rows marked as override/carrier."""
    if not manifest.exists():
        return set()
    paths: set[str] = set()
    table_re = re.compile(r"\| `([^`]+)` \| `([^`]+)` \| (.+) \|")
    for line in manifest.read_text(encoding="utf-8", errors="replace").splitlines():
        match = table_re.match(line.strip())
        if not match:
            continue
        timeline_path, core_path, note = match.groups()
        note_l = note.lower()
        if "override" not in note_l and "carrier" not in note_l:
            continue
        prefix = f"{timeline_root}/"
        core_prefix = f"{core_root}/"
        if timeline_path.startswith(prefix) and core_path.startswith(core_prefix):
            relpath = timeline_path[len(prefix) :]
            if relpath.endswith(TEXT_OVERRIDE_SUFFIXES):
                paths.add(relpath)
    return paths


def shared_text_paths(core_root: Path, timeline_root: Path) -> set[str]:
    """Find same-path overrides even before they are added to the manifest."""
    return {
        path.relative_to(timeline_root).as_posix()
        for path in timeline_root.rglob("*")
        if path.suffix.lower() in TEXT_OVERRIDE_SUFFIXES
        and path.is_file()
        and path.relative_to(timeline_root).parts[0] != "docs"
        and (core_root / path.relative_to(timeline_root)).is_file()
    }


def changed_lines_since(base_ref: str, path: Path) -> tuple[list[tuple[int, str]], list[tuple[int, str]], str | None]:
    """Return substantive added and removed lines in Git hunks."""
    result = run_git(["diff", "--no-ext-diff", "--no-textconv", "--no-color",
                      "--text", "--unified=0", base_ref, "--", str(path)])
    if result.returncode != 0:
        return [], [], result.stderr.strip() or "git diff failed"

    added, removed = [], []
    old_line = new_line = None
    for line in result.stdout.split("\n"):
        hunk = HUNK_RE.match(line)
        if hunk:
            old_line, new_line = map(int, hunk.groups())
            continue
        if old_line is None or not line:
            continue
        text = line[1:]
        if line[0] == "+":
            if is_substantive(text):
                added.append((new_line, text))
            new_line += 1
        elif line[0] == "-":
            if is_substantive(text):
                removed.append((old_line, text))
            old_line += 1
        elif line[0] == " ":
            old_line += 1
            new_line += 1
    return added, removed, None


def definitions_by_path(paths):
    return {path: unique_definitions(parse_script(text, file=str(path)).definitions)
            for path, text in paths.items()}


def definition_lines(definitions, lines):
    return {key: lines[node.start.line - 1:node.end.line] for key, node in definitions.items()}


def definition_owners(definitions):
    owners = {}
    for key, node in definitions.items():
        for line in range(node.start.line, node.end.line + 1):
            owners[line] = key if line not in owners else None
    return owners


def reverse_definition_context(relpath, core_root, timeline_path, base_ref, current_lines):
    """Use definition identity in root inventories. Fall back on incomplete evidence."""
    folder = Path(relpath).parent
    if folder.as_posix() not in {"technologies", "inventions"}:
        return None
    baseline = run_git(["show", f"{base_ref}:{timeline_path.as_posix()}"])
    old_core = run_git(["ls-tree", "-r", "--name-only", base_ref, "--", (core_root / folder).as_posix()])
    if baseline.returncode or old_core.returncode:
        return None
    try:
        old, new = definitions_by_path({
            "old Timeline": baseline.stdout, "Timeline": "\n".join(current_lines)
        }).values()
        core_definitions = definitions_by_path({
            path: path.read_bytes().decode("latin-1") for path in (core_root / folder).glob("*.txt")
        })
        core_lines = {}
        for path, definitions in core_definitions.items():
            for key, lines in definition_lines(definitions, read_text_lines(path)).items():
                if key in core_lines:
                    return None
                core_lines[key] = lines
        old_core_keys = set()
        for path in old_core.stdout.splitlines():
            if Path(path).suffix != ".txt" or Path(path).parent != core_root / folder:
                continue
            original = run_git(["show", f"{base_ref}:{path}"])
            if original.returncode:
                return None
            old_core_keys.update(unique_definitions(parse_script(original.stdout, file=path).definitions))
    except (OSError, ScriptError):
        return None
    exclusive = old.keys() - core_lines.keys() - old_core_keys
    return exclusive, definition_owners(old), definition_owners(new), core_lines, definition_lines(new, current_lines)


def retained_deletions(relpath, removed, added, source_lines, peer_lines, *, use_hints=True):
    """Flag net generic deletions whose line still has excess copies in the peer."""
    deleted = Counter(map(normalize_line, removed)) - Counter(map(normalize_line, added))
    source_counts = Counter(map(normalize_line, source_lines))
    peer_counts = Counter(map(normalize_line, peer_lines))
    retained = [line for line in deleted if peer_counts[line] > source_counts[line]
                and not (use_hints and is_timeline_line(line))]
    if not retained:
        return []
    return [Diagnostic("WARN", relpath,
                       f"{len(retained)} distinct removed line(s) may still survive in the counterpart",
                       retained[:5])]


def summarize_full_difference(core_lines: list[str], timeline_lines: list[str]) -> tuple[int, int, int]:
    diff = difflib.SequenceMatcher(
        None,
        [normalize_line(line) for line in core_lines],
        [normalize_line(line) for line in timeline_lines],
        autojunk=False,
    )
    core_only = timeline_only = timeline_hint_lines = 0
    for tag, i1, i2, j1, j2 in diff.get_opcodes():
        if tag == "equal":
            continue
        core_only += sum(1 for line in core_lines[i1:i2] if is_substantive(line))
        changed_timeline_lines = [line for line in timeline_lines[j1:j2] if is_substantive(line)]
        timeline_only += len(changed_timeline_lines)
        timeline_hint_lines += sum(1 for line in changed_timeline_lines if is_timeline_line(line))
    return core_only, timeline_only, timeline_hint_lines


def check_one_forward(relpath: str, core_root: Path, timeline_root: Path, base_ref: str) -> list[Diagnostic]:
    core_path = core_root / relpath
    timeline_path = timeline_root / relpath
    diagnostics: list[Diagnostic] = []

    if not timeline_path.exists():
        return [Diagnostic("FAIL", relpath, f"timeline override missing: {timeline_path}")]

    if not core_path.exists():
        return [
            Diagnostic(
                "INFO",
                relpath,
                "timeline carrier has no current core counterpart; no core drift can be checked for this path",
            )
        ]

    core_lines = read_text_lines(core_path)
    timeline_lines = read_text_lines(timeline_path)
    core_norm = [normalize_line(line) for line in core_lines]
    timeline_norm_set = {normalize_line(line) for line in timeline_lines if is_substantive(line)}

    added_lines, removed_lines, error = changed_lines_since(base_ref, core_path)
    if error:
        diagnostics.append(Diagnostic("FAIL", relpath, error))
        return diagnostics

    added_lines = [line for _, line in added_lines]
    removed_lines = [line for _, line in removed_lines]
    diagnostics.extend(retained_deletions(relpath, removed_lines, added_lines, core_lines, timeline_lines))
    missing_from_timeline = []
    timeline_expected = []
    for line in added_lines:
        norm = normalize_line(line)
        if not norm or norm in timeline_norm_set:
            continue
        if is_timeline_line(line):
            timeline_expected.append(line)
        else:
            missing_from_timeline.append(line)

    if missing_from_timeline:
        diagnostics.append(
            Diagnostic(
                "WARN",
                relpath,
                f"{len(missing_from_timeline)} changed core line(s) since {base_ref} are not present in the timeline override",
                missing_from_timeline[:5],
            )
        )
    elif added_lines:
        diagnostics.append(
            Diagnostic(
                "OK",
                relpath,
                f"{len(added_lines)} changed core line(s) since {base_ref} are represented in the timeline override or look timeline-specific",
            )
        )

    if timeline_expected:
        diagnostics.append(
            Diagnostic(
                "INFO",
                relpath,
                f"{len(timeline_expected)} changed core line(s) since {base_ref} look timeline-specific and were not treated as drift",
                timeline_expected[:5],
            )
        )

    if core_norm == [normalize_line(line) for line in timeline_lines]:
        diagnostics.append(Diagnostic("OK", relpath, "override content currently matches core"))
    else:
        if not (added_lines or removed_lines):
            core_only, timeline_only, timeline_hint_lines = summarize_full_difference(core_lines, timeline_lines)
            diagnostics.append(
                Diagnostic(
                    "INFO",
                    relpath,
                    "override differs from core, but no core hunk changed since "
                    f"{base_ref}; full diff summary: core-only lines={core_only}, "
                    f"timeline-only lines={timeline_only}, timeline-hint lines={timeline_hint_lines}",
                )
            )
        else:
            diagnostics.append(
                Diagnostic(
                    "INFO",
                    relpath,
                    "override differs from core; review WARN entries above for possible newly introduced drift",
                )
            )

    return diagnostics


def check_one_reverse(relpath: str, core_root: Path, timeline_root: Path, base_ref: str) -> list[Diagnostic]:
    """Check whether changed timeline override hunks look generic and core-worthy."""
    core_path = core_root / relpath
    timeline_path = timeline_root / relpath
    diagnostics: list[Diagnostic] = []

    if not timeline_path.exists():
        return [Diagnostic("FAIL", relpath, f"timeline override missing: {timeline_path}")]

    added_lines, removed_lines, error = changed_lines_since(base_ref, timeline_path)
    if error:
        diagnostics.append(Diagnostic("FAIL", relpath, error))
        return diagnostics

    if not core_path.exists():
        if added_lines or removed_lines:
            diagnostics.append(
                Diagnostic(
                    "INFO",
                    relpath,
                    "timeline carrier has no current core counterpart; changed submod lines were treated as timeline-only carrier content",
                    added_lines[:5],
                )
            )
        else:
            diagnostics.append(
                Diagnostic(
                    "INFO",
                    relpath,
                    "timeline carrier has no current core counterpart; no submod hunk changed since "
                    f"{base_ref}",
                )
            )
        return diagnostics

    core_lines = read_text_lines(core_path)
    timeline_lines = read_text_lines(timeline_path)
    core_norm_set = {normalize_line(line) for line in core_lines if is_substantive(line)}

    if relpath in UNIVERSITY_FIELDS and added_lines and removed_lines:
        baseline = run_git(["show", f"{base_ref}:{timeline_path.as_posix()}"])
        if not baseline.returncode:
            before = baseline.stdout.split("\n")
            if relpath == "common/buildings.txt":
                transition = railroad_transition(core_lines, before, timeline_lines)
                if transition and transition[0] <= dict(removed_lines).keys() and transition[1] <= dict(added_lines).keys():
                    old_rows, new_rows = transition
                    diagnostics.append(Diagnostic("INFO", relpath, "07-D05: Timeline railroad expansion",
                                                  [timeline_lines[i - 1] for i in sorted(new_rows)]))
                    removed_lines = [(i, s) for i, s in removed_lines if i not in old_rows]
                    added_lines = [(i, s) for i, s in added_lines if i not in new_rows]
            pair = university_transition(relpath, core_lines, before, timeline_lines)
            if pair and pair[0] in dict(removed_lines) and pair[1] in dict(added_lines):
                old, new = pair
                diagnostics.append(Diagnostic("INFO", relpath, "06-U: Timeline university expansion",
                                              [dict(removed_lines)[old], dict(added_lines)[new]]))
                removed_lines = [(i, s) for i, s in removed_lines if i != old]
                added_lines = [(i, s) for i, s in added_lines if i != new]

    context = reverse_definition_context(relpath, core_root, timeline_path, base_ref, timeline_lines) if added_lines or removed_lines else None
    if (added_lines or removed_lines) and Path(relpath).parent.as_posix() in {"technologies", "inventions"} and context is None:
        diagnostics.append(Diagnostic("WARN", relpath,
                                      "definition context unavailable; inspect changed lines manually"))
    generic_only, timeline_expected = [], []
    recap_lines = timeline_recap_lines(relpath, core_lines, timeline_lines) if added_lines else set()
    additions, removals = {}, {}
    exclusive, old_owners, new_owners, core_defs, timeline_defs = context or (set(), {}, {}, {}, {})
    scoped = 0
    for changed, owners, by_owner in ((added_lines, new_owners, additions),
                                      (removed_lines, old_owners, removals)):
        for position, line in changed:
            owner = owners.get(position)
            if owner in exclusive:
                scoped += 1
                continue
            by_owner.setdefault(owner if owner in core_defs else None, []).append(line)
    if scoped:
        diagnostics.append(Diagnostic("INFO", relpath,
                                      f"{scoped} changed line(s) in existing Timeline-exclusive definitions",
                                      sorted((set(old_owners.get(i) for i, _ in removed_lines) |
                                              set(new_owners.get(i) for i, _ in added_lines)) & exclusive)))
    for owner in sorted(additions.keys() | removals.keys(), key=lambda key: key or ""):
        peer = core_defs[owner] if owner is not None else core_lines
        source = timeline_defs.get(owner, []) if owner is not None else timeline_lines
        added = additions.get(owner, [])
        diagnostics.extend(retained_deletions(relpath, removals.get(owner, []), added, source, peer,
                                               use_hints=owner is None))
        peer_normal = {normalize_line(line) for line in peer} if owner is not None else core_norm_set
        for line in added:
            if normalize_line(line) in peer_normal:
                continue
            if owner is None and (is_timeline_line(line) or normalize_line(line) in recap_lines):
                timeline_expected.append(line)
            else:
                generic_only.append(line)

    if generic_only:
        diagnostics.append(
            Diagnostic(
                "WARN",
                relpath,
                f"{len(generic_only)} changed timeline line(s) since {base_ref} are not present in core and do not look timeline-specific",
                generic_only[:5],
            )
        )
    elif added_lines:
        diagnostics.append(
            Diagnostic(
                "OK",
                relpath,
                f"{len(added_lines)} changed timeline line(s) since {base_ref} are present in core or look timeline-specific",
            )
        )
    elif not removed_lines:
        diagnostics.append(
            Diagnostic(
                "OK",
                relpath,
                f"no timeline override hunk changed since {base_ref}",
            )
        )

    if timeline_expected:
        diagnostics.append(
            Diagnostic(
                "INFO",
                relpath,
                f"{len(timeline_expected)} changed timeline line(s) since {base_ref} look 1966-specific and were not treated as generic core drift",
                timeline_expected[:5],
            )
        )

    if added_lines or removed_lines:
        diagnostics.append(
            Diagnostic(
                "INFO",
                relpath,
                "reverse mode only classifies changed submod hunks; existing baseline override differences are not reclassified",
            )
        )
    elif [normalize_line(line) for line in core_lines] != [normalize_line(line) for line in timeline_lines]:
        core_only, timeline_only, timeline_hint_lines = summarize_full_difference(core_lines, timeline_lines)
        diagnostics.append(
            Diagnostic(
                "INFO",
                relpath,
                "override differs from core at baseline; no submod hunk changed since "
                f"{base_ref}; full diff summary: core-only lines={core_only}, "
                f"timeline-only lines={timeline_only}, timeline-hint lines={timeline_hint_lines}",
            )
        )

    return diagnostics


def count_by_severity(diagnostics: Iterable[Diagnostic]) -> dict[str, int]:
    counts = {"FAIL": 0, "WARN": 0, "INFO": 0, "OK": 0}
    for diagnostic in diagnostics:
        counts[diagnostic.severity] = counts.get(diagnostic.severity, 0) + 1
    return counts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Read-only drift check for TGC_Timeline_1966 full-file overrides."
    )
    parser.add_argument("--core-root", default=DEFAULT_CORE_ROOT, help="core mod root (default: TGC)")
    parser.add_argument(
        "--timeline-root",
        default=DEFAULT_TIMELINE_ROOT,
        help="timeline submod root (default: TGC_Timeline_1966)",
    )
    parser.add_argument(
        "--base-ref",
        default="HEAD",
        help="git ref used to identify changed hunks (default: HEAD; use a merge-base/main ref in CI or after commits)",
    )
    parser.add_argument(
        "--reverse",
        "--check-submod-to-core",
        action="store_true",
        help="check changed timeline override hunks for possible generic fixes that should be ported back to core",
    )
    parser.add_argument(
        "--fail-on-warn",
        action="store_true",
        help="exit non-zero when WARN diagnostics are present; intended for CI drift enforcement",
    )
    args = parser.parse_args(argv)

    core_root = Path(args.core_root)
    timeline_root = Path(args.timeline_root)
    base_ref = args.base_ref

    watched = set(WATCHED_RELATIVE_PATHS)
    watched.update(parse_manifest_override_paths(MANIFEST_PATH, args.timeline_root, args.core_root))

    diagnostics: list[Diagnostic] = []

    if not core_root.exists():
        diagnostics.append(Diagnostic("FAIL", str(core_root), "core root does not exist"))
    if not timeline_root.exists():
        diagnostics.append(Diagnostic("FAIL", str(timeline_root), "timeline root does not exist"))
    if not git_ref_exists(base_ref):
        diagnostics.append(Diagnostic("FAIL", base_ref, "base ref is not a valid git commit"))

    if diagnostics:
        watched_paths: list[str] = []
    else:
        watched.update(shared_text_paths(core_root, timeline_root))
        watched_paths = sorted(watched)
        for relpath in watched_paths:
            if args.reverse:
                diagnostics.extend(check_one_reverse(relpath, core_root, timeline_root, base_ref))
            else:
                diagnostics.extend(check_one_forward(relpath, core_root, timeline_root, base_ref))

    counts = count_by_severity(diagnostics)
    direction = "submod -> core" if args.reverse else "core -> submod"
    print("1966 SUBMOD OVERRIDE DRIFT CHECK (read-only)")
    print(f" - core root: {core_root}")
    print(f" - timeline root: {timeline_root}")
    print(f" - base ref: {base_ref}")
    print(f" - direction: {direction}")
    print(f" - fail on warn: {args.fail_on_warn}")
    print(f" - watched override/carrier paths: {len(watched_paths)}")
    print(f" - FAIL: {counts['FAIL']}")
    print(f" - WARN: {counts['WARN']}")
    print(f" - INFO: {counts['INFO']}")
    print(f" - OK: {counts['OK']}")

    for severity in ("FAIL", "WARN", "INFO", "OK"):
        items = [item for item in diagnostics if item.severity == severity]
        if not items:
            continue
        print(f"\n[{severity}]")
        for item in items:
            print(f" - {item.relpath}: {item.message}")
            for sample in item.samples:
                print(f"   sample: {sample}")

    if counts["FAIL"]:
        return 1
    if args.fail_on_warn and counts["WARN"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
