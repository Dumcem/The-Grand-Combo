"""Exercise both drift directions against an actual Git diff."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


CHECKER = Path(__file__).resolve().parents[2] / "TGC/tools/check_1966_submod_drift.py"
sys.path.insert(0, str(CHECKER.parent))
from check_1966_submod_drift import railroad_transition, timeline_recap_lines, university_transition
from lib_1966_campaign import DECISIONS


class DriftTests(unittest.TestCase):
    def test_railroad_expansion_matches_only_three_owned_assignments(self):
        def lines(level, coefficient="0.16", movement="-0.05"):
            return ["railroad = { type = infrastructure", f"max_level = {level}",
                    f"infrastructure = {coefficient}", f"movement_cost = {movement}", "}",
                    "other = {", f"max_level = {level}", "}"]

        core, old, new = lines(6), lines(8), lines(10, "0.142", "-0.044")
        self.assertEqual(railroad_transition(core, old, new), ({2, 3, 4}, {2, 3, 4}))
        self.assertIsNone(railroad_transition(old, old, new))
        self.assertIsNone(railroad_transition(core, core, new))
        for bad in (lines(10), lines(10, "0.142", "-0.04"), new + new,
                    ["fort = { type = infrastructure", *new[1:]], [*new[:2], new[1], *new[2:]]):
            self.assertIsNone(railroad_transition(core, old, bad))

    def test_university_expansion_requires_the_exact_owner_and_both_limits(self):
        for path, block, field, low, high in (
            ("common/buildings.txt", "university = { type = university", "max_level", 6, 8),
            ("interface/province_interface.gfx",
             'spriteTypes = { spriteType = { name = "GFX_province_university_strip"', "noOfFrames", 7, 9),
        ):
            with self.subTest(path=path):
                def lines(value, owner=block):
                    return [owner, f"{field} = {value}", "}" * owner.count("{")]

                core, late = lines(low), lines(high)
                self.assertEqual(university_transition(path, core, core, late), (2, 2))
                self.assertIsNone(university_transition(path, late, core, late))
                self.assertIsNone(university_transition(path, core, late, late))
                self.assertIsNone(university_transition(path, core, core, lines(high + 1)))
                self.assertIsNone(university_transition(path, core, core, late + late))
                bank = block.replace("university", "bank")
                self.assertIsNone(university_transition(path, core, lines(low, bank), lines(high, bank)))
                self.assertEqual(university_transition(path, core, lines(low, bank) + core,
                                                       lines(high, bank) + late), (5, 5))

    def test_recap_exception_follows_the_year_and_stays_on_its_own_path(self):
        repo = CHECKER.parents[2]
        core = (repo / "TGC" / DECISIONS).read_text(encoding="ascii").splitlines()
        lines = (repo / "TGC_Timeline_1966" / DECISIONS).read_text(encoding="ascii").splitlines()
        moved = [line.replace("1976", "1981").replace("1977", "1982") for line in lines]
        self.assertIn("year = 1981", timeline_recap_lines(DECISIONS, core, moved))
        self.assertIn("NOT = { year = 1981 }", timeline_recap_lines(DECISIONS, core, moved))
        self.assertNotIn("year = 1976", timeline_recap_lines(DECISIONS, core, moved))
        self.assertFalse(timeline_recap_lines("decisions/another.txt", core, moved))
        mismatched = [line.replace("NOT = { year = 1976 }", "NOT = { year = 1981 }") for line in lines]
        self.assertFalse(timeline_recap_lines(DECISIONS, core, mismatched))
        unrelated = [line.replace("country_event =", "prestige = 10\n            country_event =", 1)
                     if "country_event =" in line else line for line in lines]
        self.assertFalse(timeline_recap_lines(DECISIONS, core, unrelated))

    def test_reverse_uses_definition_identity_and_preserves_carriers(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                subprocess.run(["git", *args], cwd=root, capture_output=True, check=True)

            git("init", "--quiet")
            paths = [root / p for p in ("Core/technologies/navy_tech.txt",
                                       "Late/technologies/navy_tech.txt",
                                       "Core/technologies/other.txt",
                                       "Late/interface/buildunit.gui")]
            for p in paths:
                p.parent.mkdir(parents=True, exist_ok=True)
            core, late, other, carrier = paths
            shared = "# legacy comment \x85 remains on one Git line\ncommon = {\n    carrier_limit = 5\n}\n"
            exclusive = "timeline_only = {\n    carrier_limit = 5\n}\n"
            moved = "shared_elsewhere = {\n    generic = 1\n}\n"
            core.write_bytes((shared + "unrelated = {\n    carrier_limit = 6\n}\n").encode("latin-1"))
            late.write_bytes((shared + exclusive + moved).encode("latin-1"))
            other.write_text(moved, encoding="utf-8")
            carrier.write_text("frame = { name = old }\n", encoding="utf-8")
            git("add", ".")
            git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                "-c", "commit.gpgsign=false", "-c", "core.hooksPath=.",
                "commit", "--quiet", "-m", "Baseline")

            def check():
                code = (
                    "import sys; sys.path.insert(0, sys.argv.pop(1)); "
                    "import check_1966_submod_drift as drift; "
                    "drift.WATCHED_RELATIVE_PATHS = ['interface/buildunit.gui']; raise SystemExit(drift.main())"
                )
                return subprocess.run(
                    [sys.executable, "-B", "-c", code, str(CHECKER.parent), "--core-root", "Core",
                     "--timeline-root", "Late", "--reverse", "--fail-on-warn"],
                    cwd=root, capture_output=True, text=True, encoding="utf-8",
                )

            no_drift = shared + exclusive.replace("carrier_limit = 5", "ordinary = 7") + moved
            late.write_bytes(no_drift.encode("latin-1"))
            carrier.write_text("frame = { name = new }\n", encoding="utf-8")
            result = check()
            self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
            self.assertIn("2 changed line(s) in existing Timeline-exclusive definitions", result.stdout)
            self.assertIn("timeline carrier has no current core counterpart", result.stdout)

            # A matching line in another Core definition and a second copy in
            # Timeline each used to hide a generic addition or removal.
            late.write_bytes(no_drift.replace(shared, shared.replace("= 5", "= 6")).encode("latin-1"))
            result = check()
            self.assertEqual(result.returncode, 1, result.stderr or result.stdout)
            self.assertIn("1 changed timeline line(s)", result.stdout)
            self.assertIn("1 distinct removed line(s)", result.stdout)

            late.write_bytes(no_drift.replace("generic = 1", "generic = 2").encode("latin-1"))
            other.unlink()
            result = check()
            self.assertEqual(result.returncode, 1, result.stderr or result.stdout)
            self.assertIn("generic = 2", result.stdout)

    def test_undocumented_override_warns_on_generic_deletion_in_either_direction(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                subprocess.run(["git", *args], cwd=root, capture_output=True, check=True)

            git("init", "--quiet")
            removed = b"    name = caf\xe9\n"
            shared = b"effect = {\n" + removed + b"    generic_fix = yes\n}\n"
            paths = {}
            for layer in ("Core", "Late"):
                path = root / layer / "events/new_override.txt"
                path.parent.mkdir(parents=True)
                path.write_bytes(shared)
                paths[layer] = path
            git("add", ".")
            git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                "-c", "commit.gpgsign=false", "-c", "core.hooksPath=.",
                "commit", "--quiet", "-m", "Baseline")

            def check(*flags):
                code = (
                    "import sys; sys.path.insert(0, sys.argv.pop(1)); "
                    "import check_1966_submod_drift as drift; "
                    "drift.WATCHED_RELATIVE_PATHS = []; raise SystemExit(drift.main())"
                )
                return subprocess.run(
                    [sys.executable, "-B", "-c", code, str(CHECKER.parent), "--core-root", "Core",
                     "--timeline-root", "Late", "--fail-on-warn", *flags],
                    cwd=root, capture_output=True, text=True, encoding="utf-8",
                    env={**os.environ, "PYTHONIOENCODING": "utf-8"},
                )

            # Explicit historical carriers are absent in this fixture and independently
            # fail the CLI. Exercise the check on the new shared path with the
            # historical watchlist disabled for the fixture.
            for layer, flags in (("Core", []), ("Late", ["--reverse"])):
                with self.subTest(layer=layer):
                    other = paths["Late" if layer == "Core" else "Core"]
                    changed = shared.replace(removed, b"")
                    paths[layer].write_bytes(changed)
                    result = check(*flags)
                    self.assertEqual(result.returncode, 1, result.stderr or result.stdout)
                    self.assertIn("events/new_override.txt: 1 distinct removed line(s)", result.stdout)
                    other.write_bytes(changed)
                    result = check(*flags)
                    self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
                    for path in paths.values():
                        path.write_bytes(shared)
