# 1966 balance auditor: sources, engine semantics and evidence

The auditor is a static diagnostic tool. Successful completion means its declared
structural analysis completed, **not** that the mod is balanced or compatible with
both engines. Numerical ranges and caps in `1966_balance_rules.json` remain
**UNVALIDATED**. They have not been fitted, widened or otherwise changed.

Open design and compatibility questions are tracked in the
[re-baseline backlog](../../docs/rebaseline_backlog.md#questioni-rinviate).

## Running

From repository root (Python 3.11+; standard library only):

```bash
python -B TGC/tools/validate_1966_extension.py
python -B TGC/tools/audit_1966_balance.py --summary
python -B TGC/tools/audit_1966_balance.py --profile alice-candidate --summary
python -B TGC/tools/audit_1966_balance.py
python -B TGC/tools/audit_1966_balance.py --json
python -B -m unittest discover -s tools/tests -v
```

`--summary` keeps counts, grouped findings, catalog coverage and physical-source
signal without the detailed findings. `--json` writes structured diagnostics only
to stdout, including on input failure; it creates no report file. FAIL returns 1;
WARN/INFO return 0. Optional `--core-root` and `--timeline-root` select relative
repository directories with matching adjacent `.mod` descriptors. The tool does
not inspect the live installation, launcher, scenarios or saves.

The default `--profile alice-adopted` uses Dumcem `c11e519f`, qualified in
07.15b, with scenario format 198 and save format 48. The delta from
7a0d9023 changes industrial technology parsing, commodity throughput
reconstruction, a UI scale explanation and the railway legend. Unit
properties, research supply baskets, naval limits and calendar semantics
are unchanged. This audit does not simulate factory throughput. Use the
[industrial contracts](../../docs/technology_design.md#registro-e-diagnosi-ripetibile)
for that distinction. To reproduce the previous audit identity and inputs
run the same command in a checkout of TGC b2335e3cd. References to 2937c716
below describe the earlier analysis at its original revision. The selectable profiles
include `alice-f126b642` for the operational checkpoint, `alice_1.3.0` for the
official historical reference and `victoria_ii` for scoped Steam 3.04 evidence.
The historical command spelling `alice-candidate` aliases `alice-adopted`.
Text and JSON reports identify the selection. The V2 selection retains the
source-based checks and labels the Alice-only horizon comparison explicitly.

## Architecture and source contract

- `lib_1966_parser.py`: strict decoding, structural tree, source positions,
  duplicate-preserving occurrences, strict configuration JSON.
- `lib_1966_runtime.py`: descriptor dependency and path checks, file overlay,
  replacement paths, scheduled technologies, effective unit identifiers.
- `lib_1966_semantics.py`: context-specific properties and engine evidence,
  caller contracts, raw-to-Alice additive projections.
- `lib_1966_diagnostics.py`: structured findings and cause grouping.
- `lib_1966_mechanics.py`: conditional consumers, numerical domains and
  activation/infrastructure scenarios independent of the legacy numeric bands.
- `lib_1966_functional.py`: necessary research dependencies, bounded Alice naval
  AI selection scenarios and campaign-horizon diagnostics.
- `audit_1966_balance.py`: extraction, conditional dating, raw rule comparisons,
  projections and basket indices.

The default declared composition is `TGC + TGC_Timeline_1966`. Descriptor
`replace_path` entries remove lower-layer files in those paths; a later file at
the same runtime path replaces the earlier whole file. All effective inventions
are inventoried. Technology branch files are selected through the effective
`common/technology.txt` folders, as verified in Alice 1.3.0. Unreferenced files
are listed as excluded for that loader, with original-engine loading unverified.
Unit IDs are read from effective definitions, not inferred from filenames.
Ambiguous definitions, case-colliding paths, missing scheduled branches and an
unsupported dependency layout prevent analysis. No dictionary silently chooses
between duplicate effective unit IDs.

The legacy `scan_files`, `unit_file` and economic paths remain unchanged in the
rules JSON. They are not the source universe: effective paths are resolved from
the composition. No new file must be added to `scan_files` to be discovered.
Optional mods and any external vanilla fallback not excluded by descriptor are
explicit boundaries. Only the declared pair is composed; no current launcher
activation is inferred.

The complete effective technology/invention set supplies both extraction and
reference resolution. In particular, core `inventions/army_inventions.txt` remains
loaded; Timeline's `inventions/navy_inventions.txt` replaces the core counterpart.
A source in the repository is not, by itself, evidence of loading.

Common TXT/Lua, event and decision files are inventoried as conditional/context sources.
The effective `common/defines.lua` is selected through the same layer overlay;
only its quoted end_date is read by the targeted horizon diagnostic, not a Lua interpreter.
National modifiers, technology metadata and production scopes are recorded outside
the additive unit-stat model, never added universally to every unit. Leader,
terrain, country-history, scripted grants, economic capacity and actual acquisition
paths remain excluded systems. The tool makes no claim of complete simulation.

## Raw values versus engine-applied values

Every extracted contribution retains unit, canonical statistic, raw spelling,
raw numeric token, value, owner, unit/global scope, file/line/column and temporal
evidence. Physical source occurrences and expanded global contributions are
reported separately. Neither count is a confidence score.

There are two distinct numerical views:

1. **RAW SCRIPT scenario**: baseline plus all relevant effective source deltas.
   Existing rule comparisons retain this meaning and are tagged `raw_script` /
   `unvalidated_rule`. They are neither shared-engine progression nor confirmed
   gameplay defects. The final sum is not promised acquisition by 1966.
2. **Selected Alice applied subset**: only properties supported in that
   profile contribute, with verified integer parsing. Base fields ignored by Alice
   have no effective baseline/final. Unsupported or unverified contributions are
   excluded and counted. Milestone envelopes are computed on this subset too.
   Real arithmetic approximates engine float32; this is not a battle simulation.

Victoria II's script types, aliases and exact application remain **UNVERIFIED**
where independent evidence is absent. The numeric V2 projections are confined to independently documented consumers,
including the national geographic attrition factor at the script's values. The HoD manual supports the qualitative roles of recon, siege, naval
range/evasion/torpedoes and bases/supply; it does not establish the complete script
schema. Alice evidence must not be copied to V2.

### Pinned Alice evidence

- [Unit and modifier grammar](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt).
- [Integer conversion](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers.cpp).
- [Variable unit stats and addition](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/modifiers.hpp).
- [Technology/invention application and discovery](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/culture/culture.cpp).
- [Military consumers](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military.cpp).
- [Supply demand](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/economy/economy.cpp).
- [Construction](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/economy/construction.cpp).
- [File overlay](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/filesystem/simple_fs_win.cpp).
- [Technology scheduling](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/cultures_parsing.cpp).
- [Directory loading](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp).

`max_strength` and `limit_per_port` are discarded in historical Alice 1.3.0.
Both Dumcem checkpoints apply `limit_per_port`. The adopted one also applies
base and research `max_strength`. The schema distinguishes base
properties from technology/invention modifiers. `defense` canonicalizes to
`defence` for Alice/raw inventory only, while preserving the spelling and V2 gap.
Numeric occurrences are retained in physical source order. Alice's generated
member parser assigns the last occurrence to its internal field in each body;
distinct bodies then accumulate. This includes exact repeats, `defense/defence`
and the shared pairs `attack/gun_power`, `defence/hull`,
`reconnaissance/fire_range`, `discipline/evasion`, `siege/torpedo_attack`.
The unit domain determines the display name, not a different storage field.
For example `defence = 1 hull = 4` on a tank contributes 4, not 5.
The raw diagnostic inventory still retains both occurrences. Engine projection
JSON `data` retains the selected, superseded and excluded origins separately,
including physical block identifiers; a numeric total alone is not its oracle.
V2 precedence and shared storage remain unverified.
`build_time` and `default_organisation` are integer fields. Alice's parser consumes
the signed integer prefix without checking full token consumption: `2.5 -> 2`,
`0.5 -> 0`; `.5` and `+2` have no accepted integer prefix. Overflow and unverified
real-number syntax are reported without guessing application.
After the last base assignment, Alice normalizes land discipline at or below
zero to 1 before technology and invention modifiers are added. This includes
the default for an omitted field and a nonpositive assignment through the
shared `evasion` alias on land units. Naval evasion keeps its parsed value.
Engine projection records the normalization alongside the base provenance.
[Alice unit finalization](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L414-L419)

Free entries in definition/effect/modifier bodies, duplicate effect groups,
non-assignment effect/modifier operators and malformed known numeric values
stop structural analysis. Repeated nonnumeric base properties remain outside
the verified contract. Unsupported grouped
`supply_cost` modifier groups are preserved as explicit limitations in the
historical and previous Alice profiles. The candidate parses their commodity
entries and reports them through the separate supply basket projection. The reader remains a
structural subset, not the whole engine grammar. Required Lua/GUI patterns in the
validator remain targeted checks, not full parsers for those languages.

**Naval construction ceiling (`limit_per_port`).** In Steam 3.04 the
unit parser stores the signed value in `CSubUnitDefinition+0xA4`
(`0x005BB1F0`). The constructor initializes that field to `-1`
(`0x005BA377`), so omission is unlimited. The navy code caches a
per-country, per-class maximum.
It multiplies the cap by the number of counted ports at or above
`min_port_level` (`0x0051F818–0x0051F885`). A negative cap stores the
unlimited sentinel. An explicit cap of zero forbids new orders. A
negative `min_port_level` yields zero capacity for a nonnegative cap
(`0x0051F830–0x0051F88F`). The build checks skip the negative ceiling and reject
a class at its cached ceiling (`0x0051418D–0x005141B0`,
`0x005142DD–0x005142FD`). The getter `0x00539130` reads the country's
class count at `+0x140`. Recalculation `0x0051F990` clears that table,
increments it for ships in the country's fleets (`0x0051FA56–0x0051FAB5`)
and increments the same class entry for qualifying naval construction
orders in its provinces (`0x0051FAC3–0x0051FB45`). The normal enqueue
path adds to the province list (`0x0057D393` → `0x004B5F60`) and
recalculates the count at `0x0057D515`. This verifies that both existing
ships and queued orders consume the national ceiling. The original tooltip uses the raw field
(`0x00736D3C`) and the national ceiling (`0x0071524B`).

Alice 1.3.0 keeps the minimum port level and overseas restriction in
the construction command. It has no equivalent numeric ceiling there.
The fork's positive definitions are ironclad 10 at level 2, battleship 2
at level 4, dreadnought 1 at level 5, and Timeline aircraftcarrier 1
at level 7. The other eight explicit declarations are negative in the
Timeline composition. This is an engine divergence and supports keeping
the 3.04 fields until an equivalent is verified. No unit values changed.
[Alice unit schema](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L512-L542) · [Alice build command](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/commands.cpp#L762-L803)

**Unit presentation precedence (`priority`).** Steam 3.04 parses the
field into `CSubUnitDefinition+0x178` (`0x005BA853–0x005BA861`). In the
definition merge, a strictly higher incoming priority replaces the
sprite field at `+0x17C` and associated fields
(`0x005BDB25–0x005BDB97`). Equal priority keeps the previous fields.
The adjacent parser case for `sprite` writes the field at `+0x17C`
(`0x005BA86C`). This establishes a presentation use. The wider call
graph, including any effect on AI construction, remains unverified.
Alice's unit schema discards the field.
[Alice unit schema](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L512-L542)

## Dating and uncertainty

A technology's direct year is a reference research-scenario anchor, not an actual
country acquisition date or a universal hard gate. Positive recognized invention
prerequisites in `limit` provide conditional lower bounds, never exact discovery
dates. AND takes the maximum necessary known bound; OR needs all branch bounds
and takes their minimum. Negated/unsupported conditions remain uncertainty notes.
Synchronous updates resolve forward references deterministically; unanchored
cycles remain unknown. Probability years are recorded separately from eligibility.

In Alice 1.3.0 and then-adopted Dumcem `2937c716`, both a named predicate and the explicit `invention = name`
form search technologies before inventions. The Alice diagnostics use that
precedence for supported predicates. The former `scholarships` limit used the 1910 technology in Alice.
[06.06](../../docs/culture_design.md) removes that collision and deliberately
requires `social_science` (1870). The `chicago_school` probability modifier
still names the technology. Victoria II's precedence for ambiguous IDs
remains unverified.
[Named predicate](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/trigger_parsing.hpp#L5861-L5883)
· [02.12 named lookup](https://github.com/Dumcem/Project-Alice/blob/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49/src/parsing/trigger_parsing.hpp#L5953-L5971)
· [02.12 explicit lookup](https://github.com/Dumcem/Project-Alice/blob/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49/src/parsing/trigger_parsing.hpp#L1516-L1533)
· [Explicit invention predicate](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/trigger_parsing.hpp#L1489-L1509)

At a milestone, eligible uncertain positive effects contribute to the upper
endpoint, negative effects to the lower endpoint. Correlations are relaxed. These
are possibility envelopes under the declared model, not statistical intervals.
A whole envelope outside a configured band produces a raw-rule WARN; partial
overlap produces an evidence-gap INFO, explicitly **not PASS**. Indeterminate
findings remain visible in grouped summaries. The global grid and unit-specific
applicability are retained; they do not establish construction availability,
obsolescence dates, sustainable production or sufficient time before the Timeline development horizon.

## Economy

`build_basket_base_price_index` and `supply_basket_base_price_index` are sums of
commodity amount times configured base price. Existing economic bands compare
only these legacy indices, explicitly unvalidated. The key-goods check means at
least one listed good is present; production mapping means a recipe exists.
Neither proves economic availability or adequate quantities.

The conditional supply index uses the effective basket in each scenario and
configured base prices. In the previous and adopted profiles, nominal quantity
per commodity equals basket amount times `max(0.01, national + unit consumption)`
times relative strength. Black-flagged regiments receive no supply in this
consumer. The report assumes national modifier zero, full relative strength and
no black flag. The historical profile retains its original linear index.

The candidate inventory preserves declared per-commodity contributions from
technology and invention, including unit-specific, `army_base` and `navy_base`
scopes. Select active definitions for one country and unit type, sum each
commodity with the base basket, then floor it at zero. The audit compares the
base and all-active scenarios and includes newly added commodities in valuation.
Supply index JSON includes both baskets, physical origins, multipliers, nominal
needs and prices through the computed indices. Current market conditions,
delivery and purchases remain unobserved, and the legacy index bands apply
only to the unchanged legacy measures.

### Candidate maximum strength

For each country and type, the candidate sums the base and active unit/domain
research. Without an explicit base it uses 3 for land and 100 for naval units.
The effective maximum has a floor of 1 after the full sum. The declared sum
remains available to diagnose floor activation and reconstruct or remove the
contributions. The model preserves both values and clamps milestone bounds
after aggregation. The aircraft carrier progression is 123 + 7 + 10 + 8 + 8,
or 156 with all four inventions active.

The runtime stores relative strength. Changing the cap conserves absolute
current points up to the new cap. The authorized candidate applies combat
damage in standard points, so a full-strength unit at 156 taking 20 points of
damage keeps 136. Attrition and recovery use percentages. Offensive efficiency
and upkeep use relative strength. These are candidate decisions where native
3.04 evidence was incomplete. A maximum-strength change does not change the
hull or gun power fields, and the tool has no current-unit or battle outcomes.

### National naval attrition

The nominal direct totals are −0.30 in Core, −0.40 in Timeline without TD22
and −0.45 with `supertankers`. The native 3.04 consumer applies those totals to
the geographic component. The previous Alice consumer ignores the field.
The adopted checkpoint applies `max(0, 1 + total)` to the geographic component, yielding
0.55 with all Timeline assignments. The `supply_range` distance test and damage
from insufficient supply have separate inputs. No profile projects the original
nested TD22 assignment as ship attrition. [Provenance and native evidence](../../docs/rebaseline_backlog.md#reconciliation-timeline-0211)

## Evidence dimensions and diagnostics

Keep these separate: source completeness within the declared composition, catalog
presence, engine support, structural extraction, temporal availability,
indeterminacy and normative validity. There is no aggregate confidence score.
The retained coverage thresholds 60/80, confidence thresholds 80/50/70 and priority
weights are inactive as quality criteria; no replacement balancing thresholds were
invented. Research-anchor share is descriptive only. An empty delta denominator
provides no confidence evidence.

Every finding has severity, code, category, optional unit/stat/source, engine,
evidence type, uncertainty and a cause identifier. Categories are integrity,
source scope, engine semantics, evidence gaps, numerical rule findings, economic
indices and observations. A nonzero FAIL prevents successful completion; WARN is
not automatically a gameplay bug. JSON preserves this information for consumers.

`PRIORITY SUMMARY` orders technical/evidence categories before possible numerical
anomalies and groups common causes. It does not use prose matching or unvalidated
priority weights. `RECOMMENDED PLAYTEST FOCUS` is informational only, grouped by
unit/stat to avoid repeated milestone/final/delta entries for one underlying
progression. It is neither an instruction to playtest nor a correctness criterion.

## Independent regression evidence and limitations

The original 39 tests remain relevant to their legacy five-file extraction corpus.
New tests select effective files and unit identifiers independently of the rules,
using a separate token/stack inventory and controlled overlay fixtures. They
compare individual identities, including the retained core army inventions:
389 physical assignments / 969 expanded contributions at the audited checkpoint.
The Task 24 expanded corpus had 3,636 relevant contributions. These are observations in
tests, never program constants or normative targets.

The previous perimeter had 12 fractional organisation origins / 134 contributions.
Including the core army file exposes another 10 origins / 110 contributions.
Tests cover the original and expanded sets, engine statuses/types, aliases,
negative caller cases, explicit limitations, diagnostic categories/grouping,
conditional economy output and cross-process determinism. Fixture directories are
created under the test directory and automatically removed.

The independent inventory still shares the documented Clausewitz subset and some
scope assumptions. Hand-authored engine fixtures and pinned sources provide a
separate line of evidence; no test suite certifies the closed-source V2 executable,
actual gameplay balance or the 2,985 final/milestone intervals.

## Applied consumers and technical invariants

Alice projection now folds shared fields independently of the normative unit/stat
filters. Base assignment order and each physical modifier body are preserved;
distinct bodies accumulate after their members have been assigned. JSON `data`
exposes baseline origins, selected contributions, overwritten occurrences and
unsupported/unverified exclusions. No V2 numeric projection is inferred.

`consumer_factors` reports baseline and all-effects scenarios, holding external
battle conditions equal. Land factors are `1 + attack/10` and
`1 + defence/10`; rear factors multiply by support only for the normal
support/special deployment path. Tank is special, plane is cavalry. Eligibility
does not predict actual deployment. Maneuver target steps use integer conversion.
Infantry/guard ratios exclude discipline, organisation, costs and recruitment.
Naval factors keep small-target gun power, big-target gun power plus torpedoes,
`hull/(1-evasion)`, range and speed separate. Range above 2 covers the initial
two-center-distance separation; it is not a proportional battle advantage.
Sources: Alice v1.3.0 `military.cpp` 4891-4928, 6634-6717, 7405-7454,
7625-7718, 8115-8155 and `military.hpp` 45-47.

Technical checks are separate from numeric bands: positive time/organisation/
hull/land-discipline divisors, nonnegative ordinary consumer inputs, integer base
port/colonial/supply-score properties, and evasion in [0,1]. Evasion exactly 1 is
flagged as an immunity design question. A bad direct baseline is FAIL; a relaxed
combination envelope crossing a domain boundary is WARN with
`basis=conditional_model`, NOT a proved reachable defect. Correlations, discovery,
activation and national modifiers must still be checked. Unsupported or partial
projections do not produce a technical PASS.

Activation diagnostics preserve positive necessary references (AND union, OR
intersection, NOT excluded), research anchors, invention bounds/probability-year
notes, culture/overseas restrictions and commodity baskets. Technology predecessor
references use the immediately preceding registered technology ID, and only
when both IDs have the same area. Registration follows the branch order in
`common/technology.txt` and the definition order inside each branch file.
Country histories, scripted grants, discovery probabilities, actual construction,
industry and national ownership remain explicit boundaries.

Port progression includes BOTH `max_naval_base = 1` and
`activate_building = naval_base`: Alice sets one increase-building boolean per
technology/invention, not one increment per spelling. In the current Timeline,
`post_nelsonian_thought` contributes the previously omitted initial increment.
The research scenario has eight flags: port 7 references 1929, port 8 references
1939. Carrier activation has reference bound 1919; research/building completion
are additional requirements. This corrects the Task 25 seven-flag/1939-port-7
interpretation. No runtime content was changed to achieve that correction.
Sources: `parsers_declarations.cpp` technology_contents/invention_contents
activate_building/any_value; `culture.cpp` clear_existing_tech_effects and tech/
invention application; `commands.cpp` can_start_research/naval_unit_construction.

## Legacy normative contract

All 283 final bands, 2,702 milestone bands and associated caps remain unchanged
and UNVALIDATED. Raw comparisons retain their codes, severities and provenance
for historical comparison; text is explicitly prefixed `LEGACY UNVALIDATED` and
JSON adds `basis=legacy_unvalidated`. This does not promote a warning to a
gameplay defect. New categories `technical_invariant`, `availability`,
`mechanics` and `design_question` distinguish contracts, conditional scenarios
and choices still open. The 23-unit role taxonomy remains a design proposal.

Mandate 05 retains extraction, diagnostics, anomaly detection and progression
analysis. Evaluate integrity and applied semantics independently of normative
comparisons. A legacy threshold alone never justifies changing the mod.
Its correctness remains unknown. Derive future criteria from family intent,
historical references, engine contracts and functional goals. Record the
derivation, assumptions, uncertainty, limitations and reopening conditions
under [05-D05](../../docs/technology_design.md#05-d05--motivazioni-per-famiglia).

The independent applied-field oracle in `tools/tests/test_1966_applied.py` uses a
separate recursive token reader and literal storage schema, selects the effective
files without the rules, and compares every winning contribution's source and
value, not just the six Task 25 totals. Synthetic fixtures test repeated members,
distinct blocks, base/modifier contexts, discrete domains and consumer sensitivity.

## Necessary research dependencies and supply diagnostics

`consumer_domain` retains its relaxed envelope and selected applied contributions.
For supply consumption, a second model groups contributions by owning technology
or invention: an owner is acquired as a whole, including positive and negative
modifier bodies. It enumerates subsets of negative-net owners and closes them
under necessary positive references and the adjacent same-area predecessor
in registration order. Forced positive effects are included; unselected positive owners
can be omitted because they cannot lower the bound. **No negative condition rejects
a final acquired set.** AND unions necessary atoms; OR intersects them;
negation uses De Morgan. Alice's NOT has implicit OR children before inversion
(all direct children must be false), as checked in
[trigger_parsing.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/trigger_parsing.cpp),
`tr_scope_not`, `invert_trigger_internal` and `simplify_trigger`. Country scopes and unknown predicates supply no assumed
truth. For supported equalities, [alice_research_atom](../tools/lib_1966_functional.py#L19-L33)
checks technologies first even for `invention = X`. See [lookup precedence](#dating-and-uncertainty).

This is a conservative lower bound for **normal prefix research**, not a full
acquisition simulator. For any real state S, take its negative-net owners N and
their necessary positive closure C. Positive acquisition prerequisites persist,
so C is a subset of S. Every omitted owner in S has nonnegative net effect, hence
`base + effects(C) <= base + effects(S)`. Enumerating all subsets of negative-net
owners therefore supplies a lower bound. Unknown predicates, OR alternatives,
cycles and chance may admit impossible states; this weakens the bound safely.
Negative eligibility conditions never strengthen it. Histories, scripted/console grants, copied technologies and
arbitrary saves may bypass the model and remain unverified. Activation restrictions
are also relaxed. At most 16 negative owners (65,536 subsets) are enumerated;
missing owners, partial projections or the enumeration limit return unverified,
never a technical PASS. The bound carries an explicit
`bound_proof=necessary_positive_closure_overapproximation`; the consumer requires
that proof and a nonnegative bound before declassifying a relaxed supply warning.
Search outcomes alone never declassify it. These are computational limits, not
balance thresholds.

### Timeline research continuity

Victoria II 3.04 (Steam x86, SHA-256
`62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648`)
resets the predecessor per file at VA `00577B33`. The loader compares the
previous definition's area with the current one and writes the previous or
null technology at `+2EC` (`00577DE9–00577EE6`). Availability tests only that
link (`00569920–005699A4`). The Start tooltip at `007AA890` and the actual
callback at `007AEC10` are distinct. The callback and AI construct the same
command at `0058AD00`. Its local check (`0058B2F0–32A`) tests target status
below 1 without repeating full GUI eligibility. This static distinction
does not establish a player bypass. It may help correct reverse-engineering
maps for this executable. Recheck addresses for any other build.
[Alice at the 02.12 checkpoint](https://github.com/Dumcem/Project-Alice/blob/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49/src/gamestate/commands.cpp#L273-L305)
checks only the previous global ID if its folder index matches, despite the
broader comment. Both give the same graph for these five disjoint branches.
Year gates the target independently. The grid groups by area even across a
break. Holding only the preceding tier suffices, including after a grant.

The Timeline groups each area's 12 definitions into one run. This restores
20 edges to the 255 at `0a856b15c` and changes 52 technology and 52 invention
closures without changing their necessary reference years. The 52 associated
programs still require their named technology. Since 06.06 the twelve
cultural programs have distinct rewards instead of factory output. In all eleven land supply cases
both the model and the separate literal-tree oracle now give **0.15** without
timing constraints (previously 0.07 on the interrupted graph). The minimizing
sets no longer require 1966 technologies. This proves neither national
attainability nor a balance target. The original relaxed endpoints remain
negative. The consumer findings are INFO with
`classification=relaxed_violation_excluded_by_prerequisites`, retaining both views
and per-negative-owner forced-positive provenance. Other warnings are not removed
by this analysis. Negative prerequisite bounds remain WARN; direct invalid bases
remain FAIL.

National states can start outside the prefix model. The 02.12 Core and 03.02 Timeline fixtures
contain 26 country/technology pairs with earlier gaps (16 naval_professionalism,
7 associationism, 1 military_plans and 2 mechanized_mining). This is a coverage
limit. Two activations per profile postdate the start by nominal year.
Review individual histories before assuming a closed starting state. Grants, copies, revocations and ongoing
projects do not enforce transitive closure. Alice's [civilization transfer](https://github.com/Dumcem/Project-Alice/blob/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49/src/nations/nations.cpp#L3824-L3870)
takes a fraction of the model's active prefix per contiguous run. Reuniting
runs changes rounding and removes independent late grants after a gap.
In the controlled 9 + 3 case at half transfer, a complete model now gives
tiers 1–6 instead of 1–5 and 10–11. With tier 5 missing, full transfer
stops at tier 4. Recheck fractional transfers after any further reorder.

### Temporal acquisition contract

Alice v1.3.0 [discover_inventions](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/culture/culture.cpp#L1133)
tests eligibility for an invention not yet active; chance is evaluated separately.
[apply_invention](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/culture/culture.cpp#L587)
sets its active flag and accumulates effects. Later failure of its discovery limit
does not revoke that acquisition. Technologies and inventions are separate typed,
persistent state members; technology predecessors gate research transitions.
At each invention transition, AND/OR/NOT are evaluated against the **current**
state. Already acquired inventions are never re-tested. Chance modifiers are not
mandatory prerequisite edges. Eligibility does not guarantee discovery.

The Task 30 counterexample has base supply 1.5: A requires NOT B and gives -1;
B requires A and gives -1. A then B leaves both acquired and supply -0.5. The old
final-set NOT filter rejected it, computed +0.5 and incorrectly emitted INFO.
That was a tool bug, not a gameplay defect. Even a NOT technology condition can
cease to hold after discovery without removing the invention.

`acquisition_path` searches bounded states with a FIFO queue and memoization, not
permutations. Its support includes all boolean reference alternatives (including
OR and negative references) and technology predecessors, recursively. Omitted
owners cannot change a modeled predicate. Typed acquired sets determine subsequent
modeled eligibility and effects, so equivalent orders share one state. A recorded
sequence is checked through known transitions only. There is no final-set NOT
pruning, cycle pruning or resource-based impossibility inference.

The result distinguishes:

- `possibly_reachable`: a sequence exists in the restricted static model. This
  does not guarantee discovery or establish an Alice runtime/national witness.
- `proven_unreachable`: the complete modeled state graph was exhausted without
  an unknown transition, or a nonnegative conservative bound excludes the
  **negative-supply-state** goal. This is never a claim about grants or saves.
- `unknown`: unsupported predicates/chance semantics, unresolved owners or a
  computational limit prevent that conclusion. Unknown transitions are skipped
  for witness construction but explicitly prevent exhaustion proving exclusion.

Boolean evaluation is three-valued: false AND unknown is false; true OR unknown
is true; unresolved remaining conditions stay unknown. Only positive constant
chances exactly representable as binary32 and in the int32 conversion range (or
the default chance) permit a known possible-discovery transition. Exactly
representable sub-one chances, such as 0.5, truncate to zero. Inexact decimals
remain unknown: rounding near 1 or INT32_MAX must not produce an exclusion based
on Python's double precision.
Conditional chance modifiers, country scopes and calendar predicates stay unknown.
Positive cycles without an initial acquisition may be unreachable; an OR alternative
can break a cycle and must be included. Mutually negative requirements can prevent
joint acquisition, but that search result still does not tighten the bound.

Defaults are 16 support definitions and 4,096 visited states. Reaching a limit
returns UNKNOWN, retaining the independently computed positive-closure bound.
For supply, the separate `temporal_search` goal is any negative-supply state, not
necessarily the bound-minimizing set. A sequence and its cumulative value can mark
`reachable_in_static_research_model`; otherwise reachability remains unverified.
The actual TGC support exceeds the search perimeter; positive supply conclusions
come from the closure proof and independent corpus oracle, not assumed discovery.

This untimed model allows optional acquisition steps; it does not simulate monthly
ordering, random outcomes, research duration, campaign horizon or country history.
V2 executable behavior is not established by these Alice sources. No runtime data,
scenario, transport curve or legacy numeric threshold is changed by this repair.
[Upstream scope of the generic diagnostic repair](../../docs/upstream_delta_register.md#contributi-presentati-e-candidature-residue)

Independent temporal regressions in `tools/tests/test_1966_temporal.py` reproduce
the old failure, compare small generated graphs to a separate sequence oracle,
cover unknowns/limits and compare processes with different hash seeds/file orders.
The real supply oracle independently selects effective files, reads land bases
and effects, and enumerates positive prerequisite closures without NOT rejections;
the bound is re-derived from the actual files.

## Alice naval AI selection diagnostics

The historical profile uses this pinned evidence:

- [ai.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/ai/ai.cpp),
  `build_ships`, `update_ships`, `will_upgrade_ships`.
- [military.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military.cpp),
  `get_best_*`, `is_*_better`, `upgrade_ship`.
- [military.hpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military.hpp),
  default arguments: primary_culture=false, evaluate_shortages=true.
- [commands.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/commands.cpp),
  `can_start_naval_unit_construction` and `can_start_research`.

`naval_ai_selection` reports explicit all-unlocked stress scenarios for domestic
ports at the roster's requirement levels. It separates unlock, local port/overseas
eligibility, possible new-build choices, penalties from the verified criterion,
refit choices and actual execution (unverified). No discovery date or nation is
inferred. No shortages are assumed in these scenarios; supplied known shortages
can separately exclude refit candidates. Actual construction also needs ownership,
control, disarmament checks, goods, capacity, budget and available queues.

The historical profile ranks by **base hull** in each category and then checks
ports, with no fallback. In the previous and adopted profiles, the ranking
selects the highest base hull compatible with the assumed site and national
class ceiling. The scenario assumes there is room in the fleet budget and does
not predict additional orders after selection. Equal hull candidates remain a set here:
engine unit-ID ordering is outside the repository-order contract. Carrier hull 65
loses to battleship 70 and dreadnought 80 even at port 7. This is a conditional
selection result, not a claim that no nation ever builds carriers.

Refit uses speed/hull/gun for transports, speed/gun/hull for light ships and
gun/hull/torpedo for big ships. It uses applied national stats only when the
candidate's applied evasion is positive; otherwise it uses the base stats. Default
get_best calls exclude primary-culture-only and shortage candidates. Refit and
construction can therefore prefer different classes. The refit call does not
apply the construction port gate. `upgrade_ship` replaces the type and sets
strength to 0.01; recovery consumes repair resources. The AI's peace, battle,
AI-control, transport-use and damage-fraction checks are not simulated by this
static ranking, nor are fleet composition budgets or repeated replacement cycles.

Possible workarounds remain design questions: tuning hull/gun changes combat and
can conflict between the two selection paths; adding another big_ship cannot
create an independent carrier allocation; scripted grants require independently
verified engine effects and may bypass industrial construction. None is applied.
The diagnostic covers the selected Alice rules under explicit assumptions.
Refit, fleet composition, carrier roles and V2 AI retain separate evidence needs.
[02.12 consumer and open questions](../../docs/rebaseline_backlog.md#naval_ai--selezione-refit-e-ruolo-delle-portaerei)

## Effective campaign horizon

campaign_horizon reads the development horizon from the effective Timeline
recap decision (currently 1976.1.1). It reports the nominal end (9999.1.1)
separately. For the adopted Alice checkpoint it also reports the latest
representable relative date. Future deadlines can overflow before that date.

The diagnostic lists effective technologies and inventions as
reference_before_end, no_ordinary_use_window, or unverified.
horizon_no_use_window flags a necessary reference at or after the horizon.
Predecessors and literal eligibility gates can delay the reference year.
Probability-only years do not become gates. The reported window is an upper
bound from that reference, before research, discovery, or construction time.
Missing dates remain unverified. Historical and scripted grants may differ.

### Industrial revision 07.13

Against 95dc03f0 the adopted Alice profile retains all 1,708 warnings
with identical messages and multiplicities. There are no failures. INFO
falls from 2,990 to 2,987. Forty availability observations leave the report
and 37 enter it after merging, retiring, adding or changing prerequisites.
The year and horizon summaries now cover 1,153 definitions (300 technologies
and 853 inventions). Two non-unit field inventories change. These counts
do not establish profitability or the likelihood of reaching the last tier.

### Research progression and terminal cohorts

The five technology carriers declare 175 Core technologies and 2,653,000
nominal RP, through 1925. Their Timeline counterparts declare 300 technologies
and 9,546,600 nominal RP. These are sums of direct year and cost fields,
before prior ownership, discounts, bonuses and research income.

| Timeline cohort | Technologies | Nominal RP cost |
|---|---:|---:|
| Through 1935 | 203 | 3,708,600 |
| 1936–1945 | 20 | 902,000 |
| 1946–1956 | 28 | 1,502,000 |
| 1957–1965 | 24 | 1,594,000 |
| 1966 | 25 | 1,840,000 |

The 47 entries from 1962 onward account for 34.8% of the nominal Timeline cost.
In 1966 the five industrial entries cost 64,000 RP each and the other
20 cost 76,000 RP. At illustrative
constant incomes of 10, 20, 40 and 60 RP/day, an industrial entry costs about
17.5, 8.8, 4.4 and 2.9 years. Other entries take
20.8, 10.4, 5.2 and 3.5 years at face value. These are selected income
scenarios, not observed averages by rank. An advanced country can select
several terminal priorities with reserves and bonuses. A late industrializer
must also pay for earlier prerequisites. An uncivilized country must first
gain access to normal research. An eligible subject gets the 0.5 cost factor
only when its overlord owns the technology. Holding costs fixed, ten years
at 40 RP/day cover about 2.28 industrial or 1.92 other terminal technologies before reserves and
bonuses. Those figures illustrate why 1976 gives a usable development window
without promising completion of the tree.

A 1966 technology had zero usable days at the old 1966 endpoint, 1,826 days
to 1971 and 3,652 to 1976. Acquisition consumes part of that window. For
example, `real_time_fleet_tracking` needs `satellite_naval_coordination`
(1964) and has a base chance of 2, doubled by `maritime_aerial_coordination`.
At constant independent monthly chances of 2% or 4%, the median post-
eligibility wait is 35 or 17 months. After 60 checks the chance of discovery
is about 70% or 91%. These conditional illustrations start after research and
all other gates. A late discovery leaves less time for construction and use.
Scripted and historical grants can bypass ordinary acquisition.

Victoria II 3.04 applies a one-point RP minimum after discounts in the
inspected fixed-point routine. Development Alice keeps floating-point costs,
applies a one-point minimum to each paid channel and preserves nominal zero.
Its estimate reprices annually and models LP credits on the third, usable
from the fourth. The adopted checkpoint still has the old formula. With
TGC's span of 150, the old accidental zero for 1836 research starts in 1986.
The correction does not change the unmodified cost of the 1966 cohort
through 1976. AI prioritization and invention eligibility vary with the
engine and national state. No campaign outcome is inferred from this model.

### Conditional research paths

For the current post-06.06 counts see the [Timeline manifest](../../TGC_Timeline_1966/docs/manifest_1966_timeline.md#runtime-contents).
Mandate 05 used TGC `3968c3314d508606c4b21489aad35f59322d247f`.
The following is a reproducible static comparison, separate from the
auditor's normal output. See the [design decisions](../../docs/technology_design.md)
for how to interpret it.

**Inventory (05.01).** Count top-level definitions by type and ID in
`technologies` and `inventions`. Compare parsed ordered bodies, excluding
comments and formatting. Resolve full-file replacements before counting
using the [manifest](../../TGC_Timeline_1966/docs/manifest_1966_timeline.md#runtime-contents).
Vanilla is local Steam 3.04 data, upstream is the integrated TGC tree
`efb081dd9180ff41b4ad1c1a7601e487e9d098be`. Only Core and Core plus Timeline
are fork compositions. The shared tree feeds both engines. Alice overlays
leave these definitions in place and the Loader's
[Timeline overrides](../../tools/deploy/extender_1966_overrides.json)
select the branch and naval carriers. Equal inputs do not establish equal
consumption.

| Tree | Tiers per area | Technologies | Inventions | Technology changes vs previous (+/−/edited) | Invention changes (+/−/edited) |
|---|---:|---:|---:|---|---|
| Vanilla | 6 | 150 | 387 | — | — |
| Upstream | 7 | 175 | 623 | 32/7/143 | 245/9/312 |
| Core | 7 | 175 | 623 | 0/0/7 | 9/9/8 |
| Timeline | 12 | 300 | 853 | 125/0/29 | 230/0/4 |

ID replacements count on both sides, e.g. `school_of_manuever` to
`school_of_maneuver`. Timeline edits include AI weights, seven naval
engineering entries, `market_regulations` and `high_ways_free_ways`.
The four edited inventions are `blue_water_school`, `brown_water_school`,
`torpedo_attacks` and `advanced_fire_control`. Of the 125 new technologies,
28 predate 1936. Vanilla costs 1,890,000 nominal RP. Grouping Timeline by
army, navy, commerce, culture and industry gives 60 entries each costing
1,837,600 / 1,912,000 / 1,969,600 / 1,991,400 / 1,992,000 RP respectively.

**Projection (05.03).** Use historical Alice `2937c716` research mechanics,
Gregorian days from 1836-01-01 through 1975-12-31. Start from active
country-history technologies and zero balance. Freeze territory, rank and
branch bonuses. Sum 1836.1.1 POP sizes by valid province owner. L is
noncolonial size-weighted literacy, distinguishing primary/accepted from
other cultures (fallback 0.10 for missing nonaccepted literacy). C and K
are clergy and clerk shares of total population. R is assumed rank income,
m the fixed national modifier. Branch adjustments b follow the order above,
from nominal/effective cost minus one in the 03.03 initial and late 1962
fixtures rounded to three decimals, reconstructed from national value,
school and colonial policy where absent. Inputs below are rounded for display.

| Tag | Known | L | C | K | R | m | b | D / F owned on 1976-01-01 |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| ENG | 38 | .46969439 | .00903746 | .00372012 | 1.5 | 0 | 0, .25, .10, −.15, 0 | 153 / 186 |
| RUS | 23 | .03454455 | .01061730 | 0 | 1.5 | −.02 | −.15, −.05, .05, .20, 0 | 136 / 179 |
| PRU | 26 | .70695911 | .01030098 | .00086040 | 1.5 | 0 | .30, −.05, 0, −.15, .10 | 153 / 189 |
| SWI | 20 | .79833557 | .00950254 | .00040762 | 1 | .10 | −.05, −.15, .15, .05, .15 | 150 / 187 |
| POR | 24 | .10 | .00900510 | 0 | 1 | .02 | −.04, .01, .06, .06, .06 | 134 / 177 |
| TKG | 0 | .40 | .01052210 | 0 | 0 → 1 | −.02 | .01, −.04, .01, .06, −.04 | 123 / 176 |

Assume TKG enters ordinary research in 1870 with no grants or reserve.
Keep the same 1836 origin for demographic interpolation. Each January set

- `B0 = 4L + 3 min(1,C/0.02) + 2 min(1,K/0.04)`
- `B = B0 + g (9 − B0) min(1,(year − 1836)/100)`, central g = 0.70
- daily RP = `(B + R) (1 + m + sum of owned increase_research)`
- current RP price = `nominal (1 − (year − unlock year)/150) / (1 + b)` for independent TGC nations. The Vanilla comparison uses 140 in the same model.

Filter by year, missing ownership and immediate predecessor. D minimizes
owned count in the branch, then current price, year and lexical ID.
F first prioritizes available philosophy, then uses D. An optional focus
area precedes both. Weighted variants divide branch counts by four for
army, navy or the culture/industry pair. Never interrupt a project.
Credit income before paying the current price, carry excess, complete at
most once per day and apply new bonuses next day. Cap idle saving at 365
days of income. No paid LP channel, random grants or endogenous POP and
education feedback. Across 288 paths, 36,656 completions were aggregated
over constant-rate intervals, rounding required days up (minimum one).
Daily replay checked dates, prices and balances for the 12 central D/F paths.

**Interpretation.** D reaches no Timeline-exclusive technology in these
six central runs. F reaches 12–18, including one 1966 technology per nation.
ENG with ship construction ahead of F completes `carrier_battle_group_operations`
on 1968-07-22 and `pragmatic_systems_theory` on 1971-05-19. Separate focus
runs cannot be added. ENG D yields 117/135/153/164 with g = 0/.35/.70/1.
Removing age relief gives 111 in the central case. Halving prices from
age 20 under hypothetical overlord ownership gives 208. Catch-up therefore
depends on actual eligibility.

Philosophy contributes +9.00 cumulatively versus +0.04 from psychology.
Two conditional +0.01 invention bonuses (`mass_opinion_research`,
`policy_feedback_institutes`) are excluded. Freezing research bonuses at
initial ownership drops ENG F to 83. For each philosophy step sum its
increment times daily (B + R) after completion through 1975 and subtract
price paid. ENG F recovers `reformative_movements` in 1955. The next step,
`applied_epistemology`, yields about 38,023 RP against 65,004 paid.
Later steps also fail direct payback within this horizon. This excludes
indirect gains, displaced projects and continued play.

For n independent monthly trials at constant p starting next month,
discovery probability is `1 − (1 − p)^n` and expected useful months are
`n − (1 − p) [1 − (1 − p)^n] / p` for positive p. In ENG F, `oil_driven_ships` completes on 1969-06-23. Assuming
`military_aviation` has been discovered and counting the `sealift_doctrine` bonus,
`converted_carriers` at illustrative p = .05 has 78 trials, 98.2% and
59.3 expected months before procurement delays. These conditional paths
neither reproduce [AI selection](../../docs/rebaseline_backlog.md#technology-research-ai)
nor predict national histories or 3.04 rounding, discovery and construction.

## Provisional transport production curve

Both transports retain base time 90. Task 26 corrected the old nonpositive-time
path: six engineering cuts and two schools of -10, followed by -10 in 1919,
previously reached zero in core and -20 with Timeline's later cuts. Its bounded
-9 correction yielded one day. That was an integer positivity fix, not a balance
validation. The historical arithmetic remains tested.

Task 29 adopts the explicitly authorized provisional design: each of the six
early engineering technologies, modern_naval_design and both naval schools gives
transports a scoped -5. Timeline additionally gives -5 at
mechanized_naval_production and automated_naval_design. Other naval units retain
exactly -10 per applicable owner. Global time cuts are expanded intentionally to
the effective ten-unit core or twelve-unit Timeline roster, without compensation
modifiers or new unit IDs. Future naval classes need an intentional scoped-time
review when added.

| Research reference | Task 26 core/Timeline | New core | New Timeline |
|---|---:|---:|---:|
| Base, no effects | 90 | 90 | 90 |
| 1836 engineering, no schools | 70 | 80 | 80 |
| 1850 engineering, no schools | 60 | 75 | 75 |
| 1870 engineering, no schools | 50 | 70 | 70 |
| 1875, both schools | 30 | 60 | 60 |
| 1900, both schools | 20 | 55 | 55 |
| 1915, both schools | 10 | 50 | 50 |
| 1919, both schools | 1 | 45 | 45 |
| 1929, both schools | 1 | 45 | 40 |
| 1939 onward, both schools | 1 | 45 | 35 |

School discovery dates are not guaranteed. With zero/one/two schools, add 10/5/0
to the new post-1875 rows. All cuts are nonpositive: the full set is a lower bound
for every subset, reachable or otherwise. Independent tests enumerate transport
subsets, compare epochs and check every non-transport cut in both compositions.

At fixed required cost, the modified 45/35 days for core/Timeline spread the
theoretical daily basket demand over 45/35 days instead of one nominal day.
These are provisional procurement factors. The Alice delivery check below uses
the base time and actual purchases.

The scripts use ordinary scoped unit build_time modifiers, with no Alice-only
runtime path. Alice parser/application/consumer are covered statically. Exact V2
application, local shipbuilding modifiers, end-to-end construction, economic and
AI outcomes remain unverified. No deployment or scenario generation was performed
for Task 29; the Task 27 live/scenario remains on the earlier source state and
cannot certify these new bytes. A future runtime check must use the controlled
deployment lifecycle and a scenario generated from that verified deployment.

The generic positivity correction and generic tooling improvements remain
possible upstream contributions. This new production curve is an explicit fork
design choice; acceptance upstream is not assumed. No sync or push is involved.

### Victoria II 3.04 naval construction at enqueue

The Steam unit parser stores the fixed-point `build_time` at definition
offset `+0xC0` (`0x005BAB0D–0x005BAB23`). The ordinary construction command
passes that class definition, the ordering country and the target province to
`0x00514310`. It combines the class time with the sum of 1,000, a country
modifier from `[country+0xA60]+0x50` and, for a naval class, a province
modifier from `[province+0x9C]+0x2F8`. The resulting fixed-point time is
converted to whole days by division with truncation. In
`0x0057D3B1–0x0057D3FE` the command adds 24 times those days to the world
date representation and passes both dates into construction initialization
(`0x004911A0–0x004911AE`). This proves the modified scheduled duration at
enqueue. The mapping from the two modifier slots to script keywords,
subsequent queue progression, supply delays and actual delivery remain
outside this trace.

### Alice naval construction and scripted grants

The adopted and previous Dumcem projections use current national build time times
the global multiplier for nominal procurement and required progress days.
The old calendar floor from enqueue belongs to the historical profile.
Completion still depends on control, the queue, materials and actual progress.
[02.12 construction consumers](https://github.com/Dumcem/Project-Alice/blob/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49/src/economy/construction.cpp)

The audit emits an `alice_naval_construction` INFO row for each effective naval
class in core and in core + Timeline. Each row uses the selected unit definition,
the applied direct technology and invention effects, and the effective common
defines files. The national all-effects value is conditional on acquisition.
The global define `ALICE_NAVAL_UNIT_BUILD_TIME_MULT` defaults to 1 in Alice
1.3.0 and has no override in either current composition.

For a national time (N) and global multiplier (M), the theoretical daily
rate is (1 / (N × M)) of each required material. Alice computes each
government naval material requirement from the base basket and the provincial
cost factor `(2 - control_ratio) / 2`. It limits demand by the available
construction budget, the project budget limit and local prices. Market
satisfaction and the available construction pool affect progress. The ordinary
procurement path advances the first order in each eligible owned and controlled
province. [Time and cost factors](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/economy/construction.cpp#L186-L224) ·
[Demand and progress](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/economy/construction.cpp#L347-L420) ·
[Queue and budget](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/economy/construction.cpp#L635-L705)

With `instant_navy` off, delivery requires all three conditions:

1. The order is first in the provincial queue.
2. The required materials have been purchased.
3. The elapsed time since **enqueue** meets the unmodified unit definition's
   `build_time`.

An order can accumulate age behind another order and satisfy the calendar
condition before reaching the head. Once at the head, it still needs the
required materials. Clipper and steam transport have a base calendar floor of
**90 days from enqueue** in both compositions. Their national times of **45
days in core** and **35 days in Timeline** change the procurement rate only.
The cruiser, for example, keeps a 240-day floor with national times of 150 and
130 days. The audit leaves queue position, age, material completion and delivery
eligibility unknown without observations. The contract is source-level verified
for Alice 1.3.0. Actual delivery dates, sustained throughput and Victoria II's
delivery after enqueue remain unresolved. The scheduled-duration formula is
traced for [3.04](#victoria-ii-304-naval-construction-at-enqueue). [Enqueue date](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/commands.cpp#L805-L809) ·
[Delivery conditions](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/economy/economy.cpp#L4599-L4655)

At the historical Alice 1.3.0 checkpoint, Core and Timeline selected `TGC/decisions/3_Clean-Up.txt`. The decisions
`ai_give_warships_steamer` and `ai_give_warships_steamer_secondary_power`
each had `NOT = { has_global_flag = project_alice }` at the top level
of `potential`. Alice compiles the named trigger as always true, so the
negation stops execution before the treasury and cooldown effects. All four
Alice `sub_unit` handlers return without creating units. In canonical Victoria II,
the ordinary global flag is absent and the guard preserves the original
eligibility. The independent regression verifies all 14 original branches and
59 calls by comparing the ordered decision blocks to their pre-change
fingerprints. The 1.3.0 guard is included in the [upstream mitigation proposal](../../docs/upstream_delta_register.md#sub_unit--concessioni-navali).
[Trigger parser](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/trigger_parsing.hpp#L3107-L3115) ·
[Trigger evaluation](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/triggers.cpp#L3804-L3807) ·
[Unit effects](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L4365-L4380)

### Additional scripted naval paths

In the historical 1.3.0 compatibility configuration, Core and Timeline selected the same eight files with `sub_unit` effects.
There are 166 calls in each composition, including 59 covered by Task 34.
The 1.3.0 mitigation guarded the seven additional paths, bringing the total
to nine. The original effects and their order were preserved in Victoria II.

| Effective core source | Decision or event | Calls | Alice 1.3.0 |
|---|---|---:|---|
| `decisions/France.txt` | `ai_french_west_africa` | 11 | Skips the transport grant. Colonial events, the one-time flag and the original AI infamy reduction still apply. |
| `decisions/JAP.txt` | `imperial_japanese_navy` | 16 | The entire package is unavailable. The 80,000 charge and all package benefits are skipped. |
| `decisions/RUS.txt` | `russian_navy_reforms` | 20 | The entire package is unavailable. The AI and player charges of 100,000 and 150,000 and all package benefits are skipped. |
| `decisions/SWE.txt` | `svenska_pansarbats_foreningen` | 1 | Ineligible, including the levy on POP savings. |
| `decisions/UncivFlavor.txt` | `conscript_fishermen` | 2 | Ineligible, including the 10,000 charge and the shared 3,650-day cooldown. |
| `decisions/China.txt`, `events/China.txt` | Beiyang chain ending in `99953` | 7 | Keeps modernization and skips the foreign contract, including the supplier's 50,000 receipt and Qing's 80,000 charge. |
| `events/EIC.txt` | `9990013` | 50 | Keeps the transfer of Ceylon and skips the fleet. |

The historical mitigation excluded both the Japanese and Russian
naval packages, including their technology, port, diplomatic and reform
effects where applicable. A guard in each decision's `potential` excludes
the paid package as a whole. Ordinary research, Japan's Line of Advantage
and the separate Russian army reform remain available on their own terms.

With the historical guards loaded, Beiyang options also skipped the contract
effects when dispatched from an existing queue. Alice calls queued national
events directly, so the guards sit in the options as well as in the inviting
decision. The options use the fixed delivery province for the guard and
`THIS` for the original national effects. They do not depend on current
ownership of the delivery province. Existing queued events can still display
their original text.
Past transfers are left as recorded. These are static and source-level checks.
[Queued event dispatch](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/events.cpp#L474-L491)

All nine paths are active on Victoria II 3.04 and the adopted Dumcem
checkpoint. The six deployment profiles select the same eight source files and
166 calls. Each call uses `province = current`, which grants the ship to the
province's controller at effect time. The construction queue, goods, budget
and ordinary construction limits do not gate the scripted award. Subsequent
construction counts the new vessel toward class limits. On Alice this interaction
was verified with composed fixtures. On 3.04 the native count includes the ship,
while the immediate cache update remains unverified. Explicit `THIS`, `FROM`
and numeric destinations grant to the primary nation and select a province by
the respective scope or literal ID. The 3.04 executable trace identifies
parser `0x00886DB0` and executor `0x00886410`. Alice treats invalid IDs and
a missing national controller as no-ops.
[3.04 evidence](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/rebaseline_backlog.md#task-10--riesame-del-riconoscimento-e-dei-destinatari) ·
[Alice implementation and fixture scope](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#scripted-naval-grants)

| Path | Calls | Contract on both supported targets |
| --- | ---: | --- |
| SUB_AI_GP, SUB_AI_SP | 45, 14 | Retain port control, cumulative solvency and execution-time rechecks before effects. The main cumulative GP thresholds are 28,500 and 43,500, and the SP thresholds are 3,750 and 4,250. Preserve branch order and cooldowns. |
| SUB_FRA | 11 | Colonial effects and flag precede the single eligible port selection, which grants transports and applies −15 infamy. |
| SUB_SWE | 1 | Göteborg (329) must be owned and controlled before the package and effect, including the POP levy and flag. |
| SUB_FISH | 2 | Require an owned and controlled port at execution. The 75% and 5% draws and POP effects are local to the selected ports. The 10,000 charge and shared 3,650-day cooldown retain their original scope. |
| SUB_EIC | 50 | Release SRI and transfer to ENG before granting the fleet, and grant only when ENG then owns and controls Colombo (1321). The fleet contains 21 ships of the line, 19 commerce raiders and 10 transports. |
| SUB_JAP, SUB_RUS | 16, 20 | Require ownership and control of Edo (1649) or St. Petersburg (994) before purchase and grant. Ordinary research and the independent Japanese and Russian decisions keep their own rules. |
| SUB_BEIYANG | 7 | Use the one-supplier contract below. |

### Beiyang fleet contract

Modernization proceeds with its existing research, infrastructure and
political effects. The separate invitation selects at most one existing great
power from ENG, GER and GCF with the technology and at peace with Qing.

| Transition | Required state and effects |
| --- | --- |
| Invitation | Mark Qing's request and the supplier before queuing `99951`. An answer must match both flags and the sender. A refusal clears the request with its existing prestige and relations effects. |
| Acceptance | Recheck eligibility, consume the request, mark acceptance and call `99952` after five days with the selected supplier as sender. |
| Settlement | `99952` consumes acceptance, rechecks existence, sender, eligibility and Qing's balance, and then debits Qing 80,000 and credits the supplier 50,000 in one option. Duplicate or invalid settlements cannot move money. |
| Construction and delivery | A paid contract waits through the 730-day modifier. After expiry, periodic `99953` requires an owned and controlled Qing port. Its immediate effect rechecks the state and prefers Weihaiwei when eligible, otherwise another eligible port. All seven ironclads arrive in one province and the paid state is consumed. |

Port loss delays delivery without new payments or queued retries. If Qing
disappears permanently, there is no reassignment or refund. Existing popups
without the new contract state cannot settle or deliver. The old modernization
flag remains meaningful. The date is a minimum, because the engines run
periodic event checks. Dumcem processes autonomous events in blocks over a
32-day cycle. [Decision](../decisions/China.txt#L2202) ·
[Event chain](../events/China.txt#L8043) ·
[Modifier expiry](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/gamestate/modifiers.cpp#L958-L970)

Deterministic regressions exercise solvency, recipient control, duplicate
options, supplier changes, port loss, Qing disappearance and the construction
term. Both modified Alice compositions generated and loaded at TGC
`9ece62837` on `f126b642`. Delivery in a live campaign was outside that
check. Historical 1.3.0 safeguards remain relevant to the upstream proposal.
[Regression entry point](../../tools/deploy/tests/test_alice_profile.py) ·
[Qualification and receipts](../../docs/deployment/runtime_lab_matrix.md#qualifiche-completate) ·
[Upstream provenance](../../docs/upstream_delta_register.md#sub_unit--concessioni-navali)
