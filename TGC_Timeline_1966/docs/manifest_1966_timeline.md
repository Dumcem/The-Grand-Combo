# TGC – Timeline Extension manifest

`TGC_Timeline_1966/` is the optional runtime submod that extends
`TGC - The Grand Combination` through the current development horizon of 1976.
The launcher must enable both the Core and the Timeline descriptor. Both
inherit the nominal simulation dates 1836.1.1 and 9999.1.1. The recap dates
are conventional milestones. Only Timeline has the 1976 milestone, which is
also the current content development horizon. Both recaps allow continued
play. The 1966 cohort carries no ending behavior. With the 1836 origin
Alice can represent 65,535 playable date values through 2015-06-05
(65,534 elapsed days). From 1976-01-01 to that date there are 14,400 elapsed
days, or 14,401 dates including both endpoints. These are representation
bounds. The nominal 9999 date carries no runtime safety guarantee.

## Campaign recaps

Use Decisions to review the original campaign from 1936. Timeline
replaces that choice with the extension recap from 1976. The 1966
technology cohort has no end-of-campaign effect.

Victoria II 3.04 and Loader offer manual recaps only. Each request opens
an informational event directly. Both options dismiss the window and
leave play available. Use the game menu to finish. Repeated requests
can open several windows. These decisions use no multiplayer detection,
acknowledgements or pending flags.

Alice uses the deployed recap overrides. The adopted checkpoint keeps
manual access. The development build also checks alice_single_player
during the milestone year for automatic presentation. A manual request
records the same acknowledgement and suppresses a later automatic copy.
Both entry points check for a pending recap. Either option releases the
presenting country's lock. Use recovery only if a window disappears.
Recovery releases locks for the current country and countries returned
to AI control and preserves the campaign acknowledgement.

In development Alice single player, alice_offer_end_game asks for
confirmation. Save before confirming to resume later. Cancel returns to
the recap. Confirm opens the native final standings. Automatic choices
and timeouts cannot confirm. A pending automatic recap loaded into
multiplayer stays hidden until timeout or recovery. In multiplayer
and on the adopted checkpoint the second option closes the window.

When moving the horizon, update the legacy decision dates, the corresponding
Alice decisions and the Alice automatic event window under
`tools/deploy/alice_recaps`. Refresh the effective carrier hashes in
`components_alice.json`. The audit reads the extension decision date.

For testing the new recap contract, use a fresh campaign. Earlier saves may
contain the retired event 55 or reference the old event table. No save
migration is provided. Alice also requires a fresh scenario built from the
intended deployment.

## Research and save compatibility

The [continuous research chains](../../TGC/docs/1966_balance_audit.md#timeline-research-continuity)
move 253 of 300 Timeline technology indices relative to `0a856b15c`.
Names and the order within each area are unchanged. Generate a fresh Alice
Timeline scenario. Scenario format 195 and save format 47 still require a
matching scenario checksum. Earlier Timeline saves may be incompatible on
either engine. Keep the matching mod, engine and scenario for an existing
campaign. Core technology IDs are unchanged.

The [culture revision](../../docs/culture_design.md) preserves technology
order and renames the shared invention in place to
`experimental_social_psychology`. The technology remains `social_psychology`.
Appending three definitions to the culture addition can shift subsequent
invention indices in other files. Rebuild both Alice scenarios at the
integrated checkpoint. Save compatibility across this change is unverified.

## Descriptor

- `TGC_Timeline_1966.mod` declares `dependencies = { "TGC - The Grand Combination" }`.
- The descriptor does not use `replace_path`; the submod relies on Victoria 2's
  normal dependency and file override behavior.
- Runtime files in this submod should be treated as the 1966 layer, not as
  generic core fixes. Generic fixes belong in `TGC/` unless there is a specific
  reason for the 1966 layer to carry them.

## Runtime contents

- **Technologies:** five full technology branch files in `technologies/`
  (`army`, `navy`, `commerce`, `culture`, `industry`). Each branch keeps the
  existing TGC tree and extends its five areas to twelve tiers, for 300
  technology entries. The [verification guide](../../TGC/docs/1966_extension_audit.md)
  describes the evidence needed for functional compatibility and balance.
- **Inventions:** five additive `NEW_*_inventions.txt` files provide
  230 additional inventions (42 cultural and 30 industrial), for 853 effective definitions.
  Use adopted Alice c11e519f and regenerate both scenarios in format 198.
  Start fresh campaigns. The unchanged save version 48 does not guarantee
  compatibility. The [07.15b qualification](../../docs/deployment/runtime_lab_matrix.md#0715b)
  confirms the two Timeline commodity throughput awards missing on 7a0d9023. See [industrial decisions](../../docs/technology_design.md#07-d05--specifica-industriale-0712).
  `inventions/navy_inventions.txt` is a carrier override
  for base navy inventions that need submarine-specific 1966 effects.
- **Units:** `units/submarine.txt` and `units/aircraftcarrier.txt` define the
  timeline-only naval unit types used by late inventions and UI assets.
- **Buildings:** `common/buildings.txt` carries the 1966 building-level
  extension for forts, naval bases, and infrastructure. The railroad ceiling
  is 10 with 12 national increments including activation. The final
  11-frame `province_infra_strip.dds` includes the unbuilt state and levels
  1–10. See [07.14](../../docs/deployment/runtime_lab_matrix.md#0714).
  Forts, naval bases and universities retain level 8.
- **UI/interface:** interface carrier files support the extended technology tree,
  the extended technology tree layout, additional unit folders, expanded unit
  strips, naval combat frame counts, and level 7-8 building strips.
- **GFX:** the submod carries carrier/submarine models and animations, unit
  folder and strip assets, naval combat strip assets, extended building strips,
  and late-technology pictures.
- **Localisation:** `localisation/1966_SUP_technology.csv` and
  `localisation/1966_other_tech.csv` contain labels and descriptions for
  1966-layer technologies, inventions, and units.
- **Tooling:** the submod is covered by 1966-aware validation, balance audit,
  and core/submod drift checks under `TGC/tools/`.

## Full override and carrier inventory

These files intentionally duplicate or carry full definitions because Victoria 2
loads many data and interface definitions at file scope. Do not split,
minimize, or "simplify" these files without a focused loader check and the
submod drift checker. A smaller-looking file can silently drop inherited TGC or
Vanilla definitions when the submod is active.

| Submod file | Core/TGC source | Category | Why it exists |
|---|---|---|---|
| `TGC_Timeline_1966/common/buildings.txt` | `TGC/common/buildings.txt` | 1966 extension override | Carries level 7-8 building support for forts, naval bases, and infrastructure. |
| `TGC_Timeline_1966/decisions/TGC_Campaign_Milestones.txt` | `TGC/decisions/TGC_Campaign_Milestones.txt` | Timeline recap override | Replaces the original recap at the development horizon. |
| `TGC_Timeline_1966/technologies/army_tech.txt` | `TGC/technologies/army_tech.txt` | 1966 extension + TGC compatibility override | Keeps the full TGC army technology branch and extends each area to twelve tiers. |
| `TGC_Timeline_1966/technologies/navy_tech.txt` | `TGC/technologies/navy_tech.txt` | 1966 extension + TGC compatibility override | Keeps the full TGC navy technology branch and adds late naval, carrier, and submarine-era progression. |
| `TGC_Timeline_1966/technologies/commerce_tech.txt` | `TGC/technologies/commerce_tech.txt` | 1966 extension + TGC compatibility override | Keeps the full TGC commerce technology branch and extends it through 1966 economic systems. |
| `TGC_Timeline_1966/technologies/culture_tech.txt` | `TGC/technologies/culture_tech.txt` | 1966 extension + TGC compatibility override | Keeps the full TGC culture technology branch and extends social, political, and intellectual development. |
| `TGC_Timeline_1966/technologies/industry_tech.txt` | `TGC/technologies/industry_tech.txt` | 1966 extension + TGC compatibility override | Keeps the full TGC industry technology branch and extends industrial, infrastructure, power, and materials progression. |
| `TGC_Timeline_1966/inventions/navy_inventions.txt` | `TGC/inventions/navy_inventions.txt` | 1966 extension + TGC compatibility carrier | Preserves base navy inventions while adding submarine-specific effects that should not exist in core TGC alone. |
| `TGC_Timeline_1966/interface/country_technology.gui` | `TGC/interface/country_technology.gui` | TGC compatibility UI override | Adjusts technology-window positioning and sizing for the extended tree presentation. |
| `TGC_Timeline_1966/interface/buildings.gfx` | `TGC/interface/buildings.gfx` | Victoria 2 loader UI carrier | Adds level 7-8 fort and naval-base actor definitions while preserving the rest of the building actor file. |
| `TGC_Timeline_1966/interface/buildunit.gui` | `TGC/interface/buildunit.gui` | Victoria 2 loader UI carrier | Carries the full build-unit interface layout for additional submarine/carrier folders and the adjusted queue/list spacing. |
| `TGC_Timeline_1966/interface/combat.gfx` | `TGC/interface/combat.gfx` | Victoria 2 loader UI carrier | Increases naval combat unit strip frame counts to include the 1966 naval unit icons. |
| `TGC_Timeline_1966/interface/country_military.gfx` | `TGC/interface/country_military.gfx` | Victoria 2 loader UI carrier | Defines the additional submarine and aircraft carrier unit-folder sprites while preserving military UI sprite definitions. |
| `TGC_Timeline_1966/interface/province_interface.gfx` | `TGC/interface/province_interface.gfx` | Victoria 2 loader UI carrier | Increases province building strip frame counts for fort and naval-base levels through 8 and infrastructure through 10. |
| `TGC_Timeline_1966/interface/ships.gfx` | `TGC/interface/ships.gfx` | 1966 extension UI/GFX carrier | Adds carrier and submarine ship actor bindings for the timeline-only naval units. |
| `TGC_Timeline_1966/interface/unitpanel.gfx` | `TGC/interface/unitpanel.gfx` | Victoria 2 loader UI carrier | Increases the unit strip frame count so the unit panel can address the added unit icons. |

## Additive and asset carrier files

- `events/TGC_University_Expansion.txt` adds native province event 6204 for levels 7 and 8. Keep the two late technology references out of Core. The Loader overlay does not seed the handoff and Alice is excluded. See [06-U](../../docs/culture_design.md#06-u).

The following entries are not full textual overrides like `common/buildings.txt`,
`technologies/*.txt`, or `interface/*.gfx`. Some are purely additive 1966-layer
files, while others are asset carriers or replacement assets that can share a
path with core/TGC assets when the submod is active. Treat the `gfx/interface/`
assets with the same care as their UI references: they support extended unit
folders, unit strips, naval combat strips, and building strips, and should not
be treated as harmless standalone additions without checking UI/GFX references
and frame counts.

- `TGC_Timeline_1966/inventions/NEW_army_inventions.txt`
- `TGC_Timeline_1966/inventions/NEW_commerce_inventions.txt`
- `TGC_Timeline_1966/inventions/NEW_culture_inventions.txt`
- `TGC_Timeline_1966/inventions/NEW_industry_inventions.txt`
- `TGC_Timeline_1966/inventions/NEW_navy_inventions.txt`
- `TGC_Timeline_1966/units/aircraftcarrier.txt`
- `TGC_Timeline_1966/units/submarine.txt`
- `TGC_Timeline_1966/localisation/1966_SUP_technology.csv`
- `TGC_Timeline_1966/localisation/1966_other_tech.csv`
- `TGC_Timeline_1966/gfx/anims/Carrier*`
- `TGC_Timeline_1966/gfx/anims/Submarine*`
- `TGC_Timeline_1966/gfx/interface/*`
- `TGC_Timeline_1966/gfx/pictures/tech/*.tga`

## Maintenance guardrails

The drift checker reads the Markdown table above. Keep each full override or
carrier in a row with backticked Timeline and core paths in the first two
columns and an `override` or `carrier` label in the remaining cells. Check
both the table and the actual source paths when an inventory entry changes.


- Review the full override/carrier inventory whenever the corresponding
  `TGC/` file changes. A core-only fix can be hidden by the submod while the
  1966 layer is active.
- Run `TGC/tools/check_1966_submod_drift.py` after relevant core edits and
  `TGC/tools/check_1966_submod_drift.py --reverse` after relevant submod edits.
- Follow the [validation triggers](../../AGENTS.md#validation-trigger-policy)
  and the [validator reference](../../TGC/docs/1966_extension_validator.md).
- Keep balance changes separate from organizational cleanup. Technology,
  invention, unit, building, and UI values in the runtime files affect gameplay
  or loading behavior and should not be changed as part of documentation work.

## Università 06.09

[Contratto 06-U](../../docs/culture_design.md#06-u). Solo Timeline passa da sei a otto livelli, con due incrementi e nove fotogrammi. Il controllo inverso rispetto a 5b8a376ef segnala tre differenze deliberate, max_level 6 conservato nel Core e noOfFrames 7 sostituito da 9 solo in Timeline. Non trasferire al Core. Il coefficiente comune è 0,002. Controllare catalogo condiviso, strip e dichiarazione insieme.
