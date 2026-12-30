# 1966 extension static validator

This repository includes a lightweight static validator for the separated 1966
timeline architecture.

- Script: `TGC/tools/validate_1966_extension.py`
- Scope manifest: `TGC/tools/1966_extension_scope.json`
- Default core root: `TGC/`
- Default 1966 runtime root: `TGC_Timeline_1966/`

The [Timeline manifest](../../TGC_Timeline_1966/docs/manifest_1966_timeline.md)
defines the composition and the carrier inventory. The default validator scope
is the canonical core and Timeline pair. The assembled Loader profiles have a
separate [deployment composition](../../docs/deployment/script_extender_profile.md).

## What it checks

The validator is manifest-driven and now checks two layers:

1. **Timeline submod runtime presence and coherence**
   - Core and Timeline inherit nominal dates of 1836.1.1 and 9999.1.1.
   - The original campaign recap is available from 1936. Timeline replaces it
     at the extension milestone read from the effective decision. The validator
     checks manual-only events, direct decisions, safe option order and
     absence of the legacy event 55 path. The six-profile regression also
     checks automatic IDs, multiplayer gates and pending-window safeguards
     on the assembled Alice profiles. The scope also verifies the public
     Timeline Extension name in the README. A structural pass covers script
     composition and gates. Native GUI, final standings and launcher behavior
     require their own qualification.
   - The five timeline technology files have the expected 25 areas at 12 tiers
     each. The Timeline design additionally requires one contiguous run per
     area. A return to a previous area is valid engine syntax but loses the
     adjacent prerequisite. The validator reports it separately at the first
     returning definition. Generic dependency analysis still accepts split runs.
   - Tracked `NEW_*_inventions.txt` files are present and localized.
   - Carrier/submarine units and key binary assets exist in the submod.
   - Unit-target effects in all effective technology/invention sources resolve
     against identifiers read from effective unit definitions. The source layer
     is composed from the descriptors; a filename is not a unit identifier.

2. **Core cleanup**
   - The extension recap is absent from Core. Its backend label carries no fixed final year.
   - Timeline-only runtime files such as `TGC/units/aircraftcarrier.txt`,
     `TGC/units/submarine.txt`, `TGC/inventions/NEW_*_inventions.txt`, and the
     old `TGC/localisation/00_SUP_technology.csv` / `00_other_tech.csv` must not
     remain in core.

Known false positives such as historical Hunley submarine flavour text, province
id `1966`, and pre-existing `submarine_warfare` modifiers are not represented as
forbidden validator patterns. The ruleset also requires the root README's
Timeline name and manifest reference, and checks the presence of the extension
audit, validator guide, [mixed-file note](../../TGC_Timeline_1966/docs/TODO_mixed_files.md)
and Timeline manifest at their current paths. The drift checker additionally extracts the manifest's override/carrier
table. Structural checks and drift findings do not establish runtime behavior.
See the [verification boundaries](1966_extension_audit.md).

## Run

From repository root:

```bash
python -B TGC/tools/validate_1966_extension.py
```

Optional roots are available for compatibility/testing:

```bash
python TGC/tools/validate_1966_extension.py --core-root TGC --timeline-root TGC_Timeline_1966
```

The script exits with code `0` when all targeted checks pass, and `1` with a
failure list otherwise.

## Structural extraction contract

The shared reader `TGC/tools/lib_1966_parser.py` tokenizes comments, quoted
strings, operators and braces before constructing a tree. Newlines and inline
layout do not determine which definitions exist. Identifiers are preserved,
including uppercase names such as `IBRD` and `IDA`. Source positions contain
file, physical line, column and character offset. Every occurrence is retained;
there is no implicit last-definition-wins dictionary conversion.

Known schema keywords are matched without case, as in Alice 1.3.0's
[parser generator](https://github.com/schombert/Project-Alice/blob/v1.3.0/ParserGenerator/parser_generator.cpp).
This keyword view never renames technology, invention, area, unit or commodity
identifiers. Duplicate metadata differing only in keyword case is still ambiguous.

`parse_top_level_blocks()` now returns a tuple of `Node` occurrences, not the old
dictionary of body lines. `parse_file()` returns a `Document`; callers explicitly
select named definitions and their direct children. Unsupported free entries in
definition contexts, incomplete groups, stray closing braces, unterminated
single-line strings and unreadable inputs raise `ScriptError`. A caller cannot
consume a partial document after one of these errors.

Technology `area` and `year` are direct properties. Missing, repeated or malformed
metadata and areas outside the manifest are diagnosed, rather than allowing an
unknown year to bypass localisation checks. Years in AI/chance/limit groups are
not technology metadata. Inventions need no direct year: localisation is checked
for every tracked definition independently of dating. Definition duplicates are
checked both inside files and across the tracked files, with occurrence locations.

Unit-target checks select technology modifiers and invention effect bodies
structurally, including inline blocks. They reject free entries outside list
contexts, duplicate `effect` groups, non-assignment operators and malformed known
numeric modifiers. Alice's confirmed `defense` alias is canonicalized for this
inventory without asserting Victoria II alias support. Unsupported grouped unit
properties remain explicit semantic limitations rather than being mistaken for
scalar deltas or declared invalid runtime data solely due to this tool's subset.
Decision-year checks select the named
decision under `political_decisions` and its direct positive section gates;
comments and nested NOT conditions cannot satisfy them. Raw required-pattern
checks for Lua, GUI and documentation remain targeted manifest checks, not a
complete validator for those languages.

Decoding defaults to strict UTF-8 (an initial BOM is consumed). Legacy
localisation is explicitly read as Latin-1; `read_text(..., encoding=...)` allows
other declared encodings without lossy fallback. Invalid bytes produce a
diagnostic with byte offset instead of changing identifiers silently. String
tokenization follows Project Alice v1.3.0's single-line, non-escaping treatment
of single and double quotes; this does not certify every Victoria II string or
encoding convention. Free values and free groups are retained for list contexts;
consumers reject them where their analysis needs named definitions/assignments.

The supported subset is a structural inventory, not the complete engine grammar,
runtime file-loading model or a proof of general Alice/Victoria II compatibility.
Duplicate metadata is treated as ambiguous analysis input even where a runtime
may accept it with an engine-specific precedence. The old parser API has only
the two in-repository callers, both migrated together.

The effective-source contract now covers the declared `TGC + Timeline` pair via
`lib_1966_runtime.py`, including core army inventions. Technology scheduling is
read from effective `common/technology.txt`; invention files overlay by runtime
path. Optional mods, actual launcher state, saves and any unprovided vanilla
fallback are not certified. Localisation/tier/cleanup checks remain manifest
scoped: broadening target validation does not claim broad localisation coverage.

The validator reports physical unit-modifier limitations by property for the
selected `--profile`. The default `alice-adopted` identifies Dumcem
`c11e519f`, qualified in 07.15b. `alice-f126b642` preserves the operational
checkpoint. `alice_1.3.0` keeps the official historical reference.
`alice-candidate` is a command-line alias for `alice-adopted` and
reproduces the 02.12 capabilities under the current report identity.
`victoria_ii` inventories the scoped 3.04 native evidence and leaves the general
numeric schema unresolved. Structural PASS concerns the declared static
checks. See the [auditor contracts](1966_balance_audit.md#raw-values-versus-engine-applied-values)
for the applied subsets and remaining evidence gaps.

JSON configuration rejects duplicate keys and non-finite constants. Numeric rule
schema checks in the auditor are integrity checks, not normative validation.

Independent regression tests live outside the runtime trees:

```bash
python -B -m unittest discover -s tools/tests -v
```

They compare the current corpus to a separate token-stream/stack inventory,
exercise malformed-input failure and duplicate retention, and run the balance
report across processes and hash seeds. See `1966_balance_audit.md` for temporal
uncertainty, engine references and effect-identity checks. The tests validate
tool behavior; the normative balance parameters require their own audit.

## CI automation

GitHub Actions runs the tooling/content suite, both drift checks, this validator
and the balance summary on Linux with Python 3.14. Changes to the suites,
descriptors, core and Timeline trees, or workflow configuration trigger the
workflow on push and pull request. Manual dispatch also runs the checks.
See the [local verification index](../../docs/README.md#esecuzione-locale).

## Timeline override drift check

Some `TGC_Timeline_1966/` files are full-file overrides or carrier files. They
should behave like "current core plus the 1966 timeline hunk" when the submod is
enabled, so a later core-only fix can be hidden if the matching timeline override
is not refreshed.

When changing a core file that has a timeline override, run the default
core-to-submod read-only drift check from the repository root:

```bash
python TGC/tools/check_1966_submod_drift.py
```

This mode checks the manifest and historical watchlist as well as same-path
text overrides found in both trees. It warns about generic additions missing
from the counterpart and net deletions whose text has excess copies there.
The comparison uses normalized lines across the file. Identical text in the
wrong scope can hide drift, and intentional extra copies can produce warnings.
Purely structural edits, untracked additions, binary files and actual engine
loading need separate evidence.

When changing a timeline override directly, also run the reverse submod-to-core
check:

```bash
python TGC/tools/check_1966_submod_drift.py --reverse
```

Reverse mode compares changed submod hunks against Core. For shared
technology and invention files it parses top-level definitions and uses the old
and new line positions from Git. A definition present in the baseline Timeline
qualifies as exclusive only if its identifier is absent from both Core inventories,
including siblings in the same directory. The tool reports those changes as INFO.
For shared definitions it compares within the identified counterpart, so a
matching line elsewhere cannot hide a change. Unresolved structural context in
a changed shared file produces a WARN. Other files retain the existing line
checks and carrier handling. Review generic drift against the corresponding
definitions before porting it.


By default both directions compare changed hunks against `HEAD`, which is useful
while reviewing local edits. For already-committed branch work, pass the branch
base explicitly, for example:

```bash
python TGC/tools/check_1966_submod_drift.py --base-ref origin/main
python TGC/tools/check_1966_submod_drift.py --reverse --base-ref origin/main
```

`OK` means the line heuristic found no discrepancy for the reported check,
`INFO` marks expected timeline differences or carrier files without a current
core counterpart, `WARN` marks possible drift that must be reviewed manually, and
`FAIL` marks missing override files, invalid roots, or an invalid base ref. The
drift check is conservative: it does not attempt to prove gameplay intent, and
WARN diagnostics should be inspected before deciding whether to port a hunk into
the timeline override, port it back to core, or remove it from the submod.

CI runs both drift directions automatically for `pull_request`, `push`, and
manual `workflow_dispatch` events. CI uses `--fail-on-warn`, so drift WARNs after
a core/submod sync block the workflow until the hunk is ported to the appropriate
counterpart, removed from the wrong side, or the checker/rules are intentionally
adapted. Local runs without `--fail-on-warn` keep WARN diagnostics non-blocking
for review.


## 02.11 reconciliation

Reproduce the two Alice semantic checks and both drift directions from the
repository root.

```bash
python -B TGC/tools/validate_1966_extension.py
python -B TGC/tools/audit_1966_balance.py --summary
python -B TGC/tools/validate_1966_extension.py --profile alice-candidate
python -B TGC/tools/audit_1966_balance.py --profile alice-candidate --summary
python -B TGC/tools/check_1966_submod_drift.py --fail-on-warn
python -B TGC/tools/check_1966_submod_drift.py --reverse --fail-on-warn
```

At this checkpoint all profiles covered 300 technologies and 230 scoped inventions.
The [culture revision](../../docs/culture_design.md) raised the scoped count to 233.
07.13 brings it back to 230 through industrial consolidation (30 late industrial inventions).

| Profile | Validator | Physical findings | Audit FAIL / WARN / INFO |
| --- | --- | ---: | ---: |
| 02.06 reference | PASS | 31 | 0 / 1807 / 2972 |
| Victoria II 3.04 | PASS | 0 in verified narrow scope | 0 / 1693 / 2848 |
| Alice 1.3.0 historical | PASS | 30 | 0 / 1806 / 2974 |
| Dumcem previous checkpoint (alice-f126b642) | PASS | 30 | 0 / 1794 / 2986 |
| Dumcem at 02.12 (2937c716) | PASS | 22 | 0 / 1763 / 2987 |

The former nested `supertankers` assignment accounts for one removed property
warning. The historical and previous-checkpoint validators find 22 organisation conversions,
four unsupported supply groups and four unsupported strength modifiers.
The adopted profile retains the 22 conversions. Audit adoption also moves 12 unit
`limit_per_port` findings from WARN to INFO. The candidate removes 23 ignored
base maximums and the eight unsupported research modifiers from WARN. The two
national attrition inventories and the candidate strength contract add INFO.
The V2 profile omits Alice-only findings. The static property counts are
separate from scenario log signatures and silent handling of base fields.

Priority groups retain 120 evidence gaps and 156 unvalidated numeric-rule
groups in each profile. Both Dumcem profiles retain the 55 horizon warnings
and the legacy warning for the dreadnought consumption reduction. The
suggested playtest list remains informational and points to aircraft carrier
build time, organisation, gun power, speed and supply consumption.

Both drift directions report zero FAIL and zero WARN. Reverse drift previously
reported one WARN for seven generic-looking additions in two Timeline-only
technologies. The regression fixture also checks edits and removals in shared
definitions, same-line matches elsewhere, historical Core identity and a carrier.
The 133 Timeline tool tests, eight naval construction tests, and 14 composition
checks passed. The six deployment compositions were built as read-only source
inventories. Only the three Timeline profiles contain the new `supertankers`
effect. The separate deployment-tool suite ran 138 fixture cases with no
failures and six platform-dependent filesystem link cases skipped.
See the [backlog qualification criteria](../../docs/rebaseline_backlog.md#reconciliation-timeline-0211).

### Industrial progression (07.13)

The manifest checks cover technology structure and localization. For the separate
[industrial contract](../../docs/technology_design.md#07-d05--specifica-industriale-0712),
run `python -B -m unittest discover -s tools/deploy/tests -p test_alice_profile.py`.
This compares six effective profiles against the matrix, including national
railway sources, physical limits, direct totals and geographic modifiers.
The paid-recipient test compares selection and execution filters structurally.
Reverse drift recognizes only the exact 07-D05 railroad transition in the
railroad definition. Other assignments remain subject to the ordinary checks.
The tests do not simulate movement, construction, profitability or migration.
