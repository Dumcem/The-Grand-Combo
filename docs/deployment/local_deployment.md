# Local selective deployment

`tools/deploy/deploy_tgc.py` publishes selected runtime components from the
canonical Git working copy to a separately configured Victoria II installation.
Python 3.11+ and Git are required; no Python packages are required. Windows is
the production target. Never use the Steam installation as a working copy.

## Profiles and runtime policy

Keep all supported configurations usable with the fewest installations that
preserve compatibility, stability, data isolation and recovery. The current
layout uses Steam for TGC Core and the Timeline Extension, two dedicated game roots
for the Loader profiles, and one dedicated root shared by both assembled
Alice profiles. The [operational record](#operational-installations) lists
the revisions installed in those roots.
Reassess the need for separate roots when the mod, Loader or deployment
tooling changes. Consolidate only after demonstrating
that every profile still works, writable generated files and caches remain
isolated, and migration preserves saves, backups and functionality.

| Profile | Engine and prerequisites | Launcher selection |
| --- | --- | --- |
| `core` | Victoria II 3.04 | **TGC - The Grand Combination** |
| `core+1966` | Victoria II 3.04 | **TGC - The Grand Combination** and **TGC - Timeline Extension** |
| `core+extender` | Victoria II 3.04 x86 with Loader 3.0.0 and both plugins | **TGC - Script Extender** |
| `core+extender+1966` | Victoria II 3.04 x86 with Loader 3.0.0 and both plugins | **TGC - Timeline Extension (Script Extender)** |
| `core+alice` | Adopted `Dumcem/Project-Alice:tgc` checkpoint | **TGC - Project Alice** |
| `core+alice+1966` | Adopted `Dumcem/Project-Alice:tgc` checkpoint | **TGC - Timeline Extension (Project Alice)** |

The public name is **TGC – Timeline Extension**. Descriptors and launcher
selections use an ASCII hyphen so the label uses the same bytes across the legacy
Windows launchers and the UTF-8 tooling. Paths and profile IDs stay stable.
The Timeline name change is a descriptor update. The deployer checks
historical receipts against the exact earlier catalog digest. Rollback
restores the previous descriptor from the verified transaction backup.

`--optional ID` may be repeated for entries in the shared catalog. Each
Loader profile publishes its own directory and descriptor as a single pair.
See the [Loader profile](script_extender_profile.md) for the external bundle
and the assembly rules.

The catalog lists eight optional root components and six niche components.
`TGCPastelMap` selects a root map skin. `TGCOrganizedStacks` reads its nested
source under `TGC Niche Submods` and installs the pair directly under `mod` as
its descriptor requires. The container is never copied. `TGCLowRam` is a cache
utility, not an installable mod-directory component, and is refused.

Only Git-tracked runtime files are published, using actual working-copy bytes,
including CRLF/LF and zero-byte overrides. `TGC/settings.txt` is included.
The catalog precisely excludes core docs/tools, `gfx/flags/flags.py`, timeline
docs and Belle/Pastel readmes. Other `.txt` files are not generally excluded.
New runtime top-level entries require catalog review. Even excluded source
trees are inspected for symlinks/junctions and refused if found.

Installing files does not activate them in a launcher. Enable core and Timeline
to play the extension. Updating `core` after `core+1966` preserves Timeline,
its ownership and its prior commit; disable it in the launcher for core-only
play. There is no implicit uninstall operation. Optional-mod compatibility
with Timeline or other options is not certified by the deployment tool.

### Optional component overlaps

The static inventory checks file paths without case distinctions. These
combinations require a merged carrier or a decision about which feature
takes precedence. The assembled Alice and Loader profiles do not select
optional components.

| Combination | Overlap and consequence |
| --- | --- |
| Timeline + Less Combat RNG | The Less Combat RNG carrier of `army_tech.txt` omits all 25 Timeline technologies. |
| Timeline + Six Great Powers | The optional `defines.lua` changes the great-power limit. Timeline now inherits the nominal dates from Core. |
| Less Combat RNG + Six Great Powers | The two `defines.lua` versions disagree on the great-power limit and combat and AI settings. |
| Timeline + Direct Immigration | The two `buildings.txt` versions contain different buildings and upgrade tables. Direct Immigration adds two migration buildings and omits the Timeline levels 7–8 and their colonial points. |
| Timeline + Apocalypse | `backend.gui` carries the extended date display in one copy and omits the second rank list in the other. |
| Belle Cartographie, HFM, HoI3 and Pastel | Each of the six pairs shares at least one asset path with different bytes. |
| Fantasy Formables + Endonymic Localisation | Eight Byzantine government localisation keys compete across different files. |

Apocalypse and Fantasy Formables also share byte-identical
`localisation/vt_localization.csv`. A separate scan found no duplicate
country or province event IDs in different files among the compared
components. These checks establish overlap and content. The launcher order
and combined runtime rendering remain unverified.

Direct Immigration uses country ownership to clean up selectors,
immigrators and expulsion modifiers under AI control. Its activation and
stop paths previously named an undefined region. Its stop option also
cleans up the acting player's provinces. Other human players' provinces
are outside both cleanups. The Apocalypse victory uses the declared
`any_land_province` region to remove the outbreak, including in unowned
land. Both regional files now cover the same 2,985 land provinces. The
previous `region.txt` omitted 3510–3530, including the province already
targeted by three Cherkasy renaming rules.

### Project Alice profiles

Use a Victoria II game-data root prepared with the verified Windows runtime
package for the adopted checkpoint `c11e519f0971bffe7a4127284923e575884fc7e7`
(`tgc-checkpoint-2026-12-30`, [qualification 07.15b](runtime_lab_matrix.md#0715b)).
Both profiles use `Alice-TGC-releases/2026-12-30-c11e519f-win64-sse-runtime`.
The manifest SHA-256 is `45141b1c2efcc787e6cc79daaa3e943c1b7001fe6109826ed41cf94b4443fdba`.
Use the compiled commit in BUILD.json. Its adoption context dates from the build.
The lab checks the engine package. The mod deployer manages TGC content separately.
The
[engine package documentation](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#windows-runtime-packages)
describes the package identity and required assets. The
root must be separate from the targets of the four Victoria II deployment
profiles. Both Alice profiles can use the same dedicated root. Pass
`--profile core+alice` or
`--profile core+alice+1966` to `plan`, `apply`, `verify` and `rollback`.
Select the single corresponding entry in the Alice launcher. The 1966 entry
already includes the canonical Timeline. The launcher's `-modsMask` matches
substrings. The current full names select distinct entries. The old
Timeline label also matched the Core mask. For automated generation,
expose only the intended descriptor, use its full display name and
verify the effective roots in the scenario header.

The deployer assembles core, the selected Timeline and the Alice event overlay
before staging. It generates one descriptor per profile from `TGC.mod` with
its own path and user directory, and updates that payload's map definition path.
Each event file has one runtime path. `tools/deploy/alice_overlay.json` pins
the original hashes for replacements and declares the added localisation and
scripted trigger. When a covered core event file changes, reconcile the overlay and update the
corresponding hash after checking the event contracts. The combined profile
also checks the canonical Timeline override list used by the Extender build.

After selecting the Timeline carriers, the deployer applies
`recap_overrides` from `components_alice.json` against their normalized
SHA-256 hashes. The corresponding script in `tools/deploy/alice_recaps`
mirrors the selected repository path. Preserve the Alice automatic events,
pending-window recovery and native confirmation when reconciling changes
to the manual-only x86 scripts. Verify both assembled Alice profiles.

The Alice factory trigger covers completed factories, including closed ones,
in the owner's part of a state. When a factory type changes in either profile,
update the shared predicate and run the Alice profile tests.

### Scenario compatibility and rollback

Regenerate both scenarios in format 198 after verified deployment. Start new
campaigns with save format 48. Scenario 197 is obsolete even though the save version stays at 48.
Saves before format 48 lack agricultural land history. A save also needs the
matching scenario checksum, so retain the matching engine, TGC data and
scenario for any campaign that must remain playable. Preserve installed
files and caches until a separate deployment is authorized.

Keep `tgc-checkpoint-2026-12-10` (2937c716, 195/47) and its tree-equivalent
`2026-12-10-8c207d3f-win64-sse-runtime` for historical reproduction.
For rollback retain engine `f126b642cff401e229765c1f29486eaa3ba0e616`,
tag `tgc-checkpoint-2026-12-02`, package
`2026-12-03-f126b642-win64-sse-runtime` and manifest SHA-256
`aacceac94667d84a04947111bab63a46c00d1ec51637ff87cbd1fd6bd9722598`.
The historical qualification used TGC
`0bf8f38b0bcca7507979974436d2decd11251dff`. The operational revision and
scenario identities are recorded below. The historical qualification
exports retain the receipts but lack the two scenario binaries. Reuse an
existing scenario only when its engine version, deployed inputs and
checksum match. Otherwise, generate and verify a new scenario from
authorized inputs. [Scenario evidence](runtime_lab_matrix.md#alice-dumcem)

### Operational installations

The local deployer state records the following installed TGC revisions. In
the Alice root all 713 indexed files match operational `f126b642` (193/47)
on 26 December 2026. Neither Loader root nor Steam contains Alice executables. The **Project Alice - TGC** Start menu
shortcut uses that dedicated working directory.

| Target | Installed profiles | Recorded TGC revision |
| --- | --- | --- |
| Victoria II Steam | `core+1966` | `608d1867d429004d9e1acae98c67ecf7de6757d4` |
| Dedicated Loader roots | `core+extender` and `core+extender+1966`, one per root | `608d1867d429004d9e1acae98c67ecf7de6757d4` |
| Dedicated Alice root | `core+alice` and `core+alice+1966` | `d9a91906042061e26b73b70c2ec26fcf80296347` |

A read-only inspection found the twenty old theocratic rebel filters and
the version of event `44840` without its uniqueness guard in all five
effective component directories. A future authorized TGC deployment should
include both fixes. Choose the affected profiles, review their plans and
retain the package and current rollback. The state record and spot checks
are evidence of those files and revisions. Use `verify` to validate all
managed bytes for a deployment. See the [scenario qualification](runtime_lab_matrix.md#alice-dumcem)
for the tested repository revision.

The Alice cutover verified both assembled deployments and generated and
loaded the operational scenarios `TGC-Dumcem-Core-193.bin` and
`TGC-Dumcem-Timeline1966-193.bin` to a responsive initial window. These
scenarios precede the theocratic fix. They recorded 20 and 54 nonfatal
errors respectively, with 320 warnings in each profile. The cutover
receipts under `Task09B` include the deployment plans, manifests, individual
generation and loading records, and before/after hashes. The corresponding
scenario SHA-256 values are
`e7b0a63b5c359c0e7a03d1d15e7795f1c82730fb9ed82222cb35c35fcf2b38cf` for Core
and `05b1dc8b4a476a96303f2632aa83b20273b9e377621e0f10035b189b67a82083` for Timeline.
[Cutover evidence](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/rebaseline_backlog.md#alice-task-09)

For TGC updates use `plan → apply → verify` for each selected profile and
generate a fresh Alice scenario from the verified deployment. An engine
update first requires explicit checkpoint adoption and verification of
the full package. When replacing binaries, account for the launcher's
`Alice512.exe` and `AliceSSE.exe` fallbacks so an older variant cannot
open a newer scenario. The Release SSE package installs its main engine
as `Alice.exe`. The multiplayer path asks for `AliceSSE.exe` and needs
separate verification before use. [Launcher source at the adopted checkpoint](https://github.com/Dumcem/Project-Alice/blob/c11e519f0971bffe7a4127284923e575884fc7e7/src/launcher/launcher_main_win.cpp#L244-L333)

The historical 1.3.0 configuration can be restored using
`ProjectAliceInstallations/task09b-official-1.3.0`, which preserves the
installation manifest, 438 payload hashes, the five old executables and
the format-183 scenario cache. With the engines closed and explicit
authorization for restoration, disable the Dumcem shortcut, set aside the
format-193 cache files, restore the official binaries and format-183 cache
from backup and verify the hashes. Preserve saves in their original
format. Recover managed TGC pairs separately with the
[transaction rollback](#rollback-and-interrupted-publication).

## Target configuration and commands

The repository defaults to the tool's repository root, verified by Git and the
canonical origin URL. `--repo-root` supports explicit fixture/canonical roots.
`--game-root` is required; the tool does not autodetect or authorize Steam paths.
`config.example.json` illustrates configuration values and is not loaded.
Supply the path manually. No machine-specific configuration is committed.

PowerShell examples (substitute an explicitly chosen installation):

```powershell
$gameRoot = 'D:\Games\Victoria 2'
python -B tools/deploy/deploy_tgc.py plan --game-root "$gameRoot" --profile core
python -B tools/deploy/deploy_tgc.py plan --game-root "$gameRoot" --profile 'core+1966'
python -B tools/deploy/deploy_tgc.py plan --game-root "$gameRoot" --profile core --optional TGCOrganizedStacks
```

For each dedicated installation, pass its `--profile` on all four commands,
including `apply`, `verify` and `rollback`. The Loader profiles use
`components_extender.json` and `components_extender_1966.json` respectively.
Existing transactions keep their catalog bindings. Each Loader profile needs
its own game root outside `steamapps`. The tool rejects mixed Loader or shared
pairs, and rejects links to another root's generated plugin CB file. The
transaction manages the selected directory and descriptor. Both plugins,
their INIs and the generated CB file remain external to the transaction.

`plan` emits JSON to stdout and creates no state, backup, staging, probe, log or
installation file. It reports changes, ownership/adoption, preserved root
entries, old/new fingerprints and blockers. Exit 0 means prerequisites passed;
adoption may still be required. Exit 2 means diagnostic output with blockers
(including dirty Git). Exit 1 means an error, including untrusted metadata.

For a future real deployment, save a plan outside the repository and game.
Use the same target, profile and state root for each command.

```powershell
$target = @('--game-root', $gameRoot, '--profile', 'core+1966')
python -B tools/deploy/deploy_tgc.py plan @target |
    Set-Content -Encoding utf8 "$env:TEMP\tgc-plan.json"
# Review the plan before applying.
python -B tools/deploy/deploy_tgc.py apply @target --plan-file "$env:TEMP\tgc-plan.json"
python -B tools/deploy/deploy_tgc.py verify @target
# To undo a selected transaction when needed
python -B tools/deploy/deploy_tgc.py rollback @target --transaction-id '<32-hex-ID>'
```

UTF-8 JSON with a BOM from Windows PowerShell 5.1 is accepted. A saved plan
contains fingerprints, not permission to bypass guards. Apply rebuilds the
complete plan and refuses changes in source bytes/HEAD/clean state, catalog,
live, state, target, selection or preserved root inventory. It repeats this
comparison under its own lock before staging.

## Clean Git and first adoption

Only a clean working tree can produce an applicable commit-attributable plan.
Dirty trees produce diagnostic plans explicitly blocked from apply. This allows
review while developing without misrepresenting an approved build. Review and
commit the tool before the eventual real applicable plan. The tool never
commits or fetches. A dirty-build mode is not implemented.

Known directory names do not establish ownership. Existing unowned selected
pairs are marked `adoption_required`; applying them requires deliberate adoption:

```powershell
python -B tools/deploy/deploy_tgc.py apply @target --plan-file "$env:TEMP\tgc-plan.json" --adopt-existing
```

This backs up complete previous selected pairs, including stale files, local
documentation, empty directories and old descriptors. It does not adopt
unselected components. Owned live drift blocks apply. Adoption intent is
recorded with the accepted plan; it cannot bypass corrupt existing state.

## Transaction, manifests and local state

Flow: preflight -> locked revalidation -> immutable transaction recording ->
staging verification -> backup -> per-unit replacement -> full verification ->
manifest/state recording -> corroborated completion receipts.

Production metadata defaults to
`%LOCALAPPDATA%\TGCDeployment\targets\<target-id>\`, with `state.json`, `plans`,
`manifests`, diagnostic journal mirrors in `transactions`, immutable `records`,
and `completed`, `rollback-authorized`, and `restored` receipts. `--state-root`
overrides the base for disposable simulations. Do not move, edit or discard
metadata while it owns a target. Transaction metadata schema 2 is required;
legacy journals without new records are refused and require intervention.
Catalog and plan schema versions remain unchanged.

Staging, backup, rollback staging, displaced payloads and the operational
journal live at `<game-root>\.tgc-deploy\transactions\<transaction-id>\`, outside
`mod` and on the same volume. Each transaction also has `record.json` and copies
of its receipts there. Record/receipt pairs must agree with the independent
local-state copies before use. Immutable means written once by the tool and
checked against the other copy; files are not OS write-protected or signed.

The record binds the full accepted plan, transaction/target IDs, game/state
roots, generation, profile and exact selected pairs, source identity, catalog
digest/policy, old/new snapshots, previous state and adoption intent. The plan
fingerprint and previous-state digest are checked again. Operational paths are
rebuilt from the configured target, validated transaction ID and catalog.
Historical verification and recovery require the exact catalog digest from the
record. For the retired Performance Addon, the tool can reconstruct the
previous shared catalog during validation when its digest matches the record.
New plans always use the current catalog. Future catalog changes require a
review of the historical records they affect.

The journal repeats the record authority fields and digest, which must match.
Mutable fields describe intent, per-unit progress and diagnostic errors.
Statuses include `planned`, `staging`, `publishing`, `verifying`, `verified`,
`rolling-back`, `rolled-back`, and `recovery-required`. Status alone cannot prove
completion, confer ownership or authorize rollback. Corroborated completion
receipts bind the entire manifest digest to the record. Restored receipts mark
finished rollback/recovery; rollback-authorized receipts bind its mode.

`journal.status` is operational metadata, not terminal authority. A valid,
corroborated `rollback-authorized` receipt keeps the transaction pending until
a valid, concordant `restored` receipt exists. The earlier apply's `completed`
receipt does not cancel that rollback, even if only the journal status is
changed to `verified` or `rolled-back`. Pending classification reuses record,
journal, receipt-pair and completed-manifest validation; inconsistent metadata
fails closed. Terminal classification also requires the corresponding terminal
journal checkpoint; an interrupted checkpoint can be completed by retry.
New apply operations are blocked before creating a transaction or staging while
rollback/recovery is incomplete, including byte-identical payloads. Verify
refuses to report a consistent target while such a transaction is pending.

The manifest records schema/policy, repository, branch, full commit, clean
status, profile, mappings, per-file path/size/SHA-256, counts/bytes/content digest,
UTC timestamp, transaction, outcome, backup and prior state. Content digest
uses sorted path/size/hash data, not dates. With `core.autocrlf`, commit alone
does not identify deployed bytes.

Ownership is per component. Plan and verify reconstruct an ownership ledger
from validated records and completed, unrestored transactions ordered by
generation. Every state entry must exactly match it: component, transaction,
commit, mapping and snapshots. Completed journals and manifests are
corroborated, including target/schema, selection, full payload, counts and
hashes. Missing, corrupt, foreign or inconsistent metadata makes state
untrusted and requires recovery/intervention. Adoption cannot mask corruption.
A valid older manifest or identical live bytes cannot override a later owner.

Preserved optional components retain their prior identity or remain unowned.
Verify also checks actual paths, sizes, hashes, directory layout and absence
of extras; it reports commit, transaction and manifest payload digest per
component. A manifest can cover several components. Backups are retained
indefinitely; no automatic purge is provided. Rollback retains original backups
and displaced newer files.

## Rollback and interrupted publication

Multiple directory/descriptor replacements are not globally atomic. Publication
persists intent before each rename; recovery compares old/new/absent snapshots.
Every enumeration error aborts snapshot construction with path and cause. A
partial scan never produces an accepted snapshot. Automatic restoration is
attempted for staging/publication/verification errors.

The rollback command distinguishes two operations from corroborated receipts,
independently of journal status: normal rollback of a completed transaction,
and recovery of incomplete publication. Normal rollback initially requires its
exact verified live bytes and current ownership. Recovery permits only previous
ownership or the transaction's exact prospective state entry (the crash window
before completion). Neither can override a subsequent owner. All selected
units and unrelated ownership are checked before live mutations; previous
ownership is merged only for the recorded selection.

Rollback uses **backup -> rollback staging -> hash verification -> rename**.
Backups are never copied directly into live. All required old payloads are
prepared and verified before any live displacement. Each unit records
`not-started` (implicit), `preparing`, `ready`, `displacing`, `displaced`,
`publishing`, `published`, and `verified`. A corroborated rollback-authorized
receipt binds the operation mode before rollback begins. Intent is persisted
before moving live into deterministic transaction-local `displaced/<unit>` and
before publishing verified staging. Originally absent components are displaced
and left absent with the same progress tracking.

Retry inspects live, backup, staging and displaced snapshots for every unit and
can infer completed renames before their following checkpoint. A partial copy
is discarded only from derived rollback staging with a preparing checkpoint,
after link/scan checks. Verified old live is kept. Unexpected contents/phases
are refused before further live mutations. Interrupted rollback retains
recovery-required and blocks apply; initial refusal of an untouched completed
transaction leaves it completed. Correct the diagnosed obstruction and retry
rollback for that ID. Do not edit journals to suppress blockers.
If both restored receipts exist but the terminal journal update was interrupted,
`restored` is necessary but not sufficient for terminal success. Before updating
either journal copy, retry revalidates the immutable record and its concordant
copies, transaction/target/selection/mapping bindings, and the previous apply's
provenance. For a completed apply, both `completed` copies must agree with that
record and a valid manifest, including its schema, target, transaction, digest,
mapping and snapshots. Both `rollback-authorized` copies must agree and bind the
correct rollback/recovery mode; both `restored` copies must bind the same record
and agree with that authorization. An authorized rollback cannot become recovery
merely because its `completed` receipts disappear. Incomplete-apply recovery
does not require a completed-apply manifest.

Missing, corrupt or inconsistent required terminal evidence fails closed before
changing journals, state or live; retry does not repair that evidence. Correct
live bytes alone do not mean the transaction is formally concluded. Only after
all provenance checks, corroborated ownership/state validation and verification
of old live bytes does retry set the terminal journal to `rolled-back`, without
another live replacement. Inconsistent evidence remains detectable by `pending()`.

The target lock distinguishes the current call's unique token from another
owner. Pending transactions are enumerated even when a lock exists. Apply
rechecks under lock before staging and ignores only its own lock. Rollback also
refuses other pending transactions. `--recover-lock` removes a stale lock only
when its recorded PID is demonstrably absent and lock contents are unchanged.
Inspection failure and PID reuse are handled conservatively.

JSON writes use a unique same-directory temporary created exclusively, complete
writing, flush, file fsync, close, then os.replace. Preexisting temporary files
are not reused or cleaned up. Only the current call's temporary is cleaned up.
Windows metadata replacement retries only access denied and sharing violations
(WinError 5 and 32). It rechecks both paths before each of at most six attempts,
with at most 775 ms of scheduled wait per replacement. Each attempt uses the
same fully written, closed temporary. A reader that denies delete sharing can
block replacement even while the target lock excludes other deployment writers.
Other errors surface immediately. A persistent denial follows the existing
rollback or recovery path. If the denial also prevents persisting recovery
status, the command reports the transaction ID and original error. The last
durable journal and the backups remain the recovery evidence. Release the lock
on the affected file before retrying the documented rollback for that ID.
Directory fsync is attempted outside Windows; Windows has no portable
standard-library directory flush here. Individual replacements/renames do not
guarantee power-loss atomicity across multiple metadata files or hardware.
A crash leaving one record/receipt copy, missing initial journal, corrupt
metadata or unreadable backups stops automatic operations and requires manual
inspection. Authority is deliberately not inferred from one copy. Retain all
metadata/backups and report recovery evidence.

## Safety, UAC and limits

The tool validates canonical origin/root, installation markers, nonoverlapping
source/target/state, descriptor names/paths/dependencies, catalog selections,
Windows-invalid paths and case collisions. Source roots inside Legacy or a
steamapps ancestor are refused. Lexical ancestors and traversed entries are
checked for symlinks/junctions/reparse points; observed links are refused.
The same checks apply to backup reads and rollback staging. These are path-based
checks, not race-proof handle-relative filesystem operations. Source/HEAD/live
are checked again before publication and staging hashes are verified. Free
space is checked by a conservative estimate, not reserved with an OS quota.

Apply checks active game/launcher processes with Windows tasklist, including
`Alice512.exe` and `AliceSSE.exe`, runtime variants the adopted launcher
can start, and selected live files with exclusive DELETE-access
handles. Process inspection failure is
refused. A unique temporary probe checks write/rename capability only in the
tool workspace and is removed before the transaction. Windows directory ACL
rights to add files/subdirectories and delete children are probed without
mutation. ACL changes can still cause failure. No ACL changes, automatic
elevation or forced read-only attribute clearing are performed. Use appropriate
permissions for Program Files; plan and verify need read access only.

Checks cannot prevent a noncooperating process modifying files after a check.
Locks, antivirus and filesystem errors may arise. Rollback recovers documented
checkpoint states or refuses ambiguous ones without further live mutations.
This is a cooperative local tool. It detects accidental corruption, inconsistent
metadata and single-authority-file manipulation. It does not defend against an
administrator coordinating changes to both copies, catalogs and receipts or
changing filesystem paths during an operation. Windows link/ACL/process checks
and durability are best-effort observations with TOCTOU/power-loss limits.

Only selected catalog directory/descriptor pairs are replaced. The tool does
not mirror/delete root mod, select ownership using TGC*, or modify CWE,
CWE.mod, dummy.txt, unselected mods, saves or user cache. Its probe, staging,
metadata and recovery data are the additional objects it creates. Plan has
none of these writes.

## Project Alice and validation boundary

Deployment verification covers the assembled files. Engine installation,
scenario generation, mod activation and runtime compatibility are separate
steps. See the [qualification matrix](runtime_lab_matrix.md#qualifiche-completate).
Follow the [verification policy](../../AGENTS.md#runtime-verification-policy) when choosing runtime checks.
The [1966 validation triggers](../../AGENTS.md#validation-trigger-policy) and [drift policy](../../AGENTS.md#tgc-core--1966-timeline-submod-synchronization) apply separately. The Loader Timeline profile also checks its
effective file inventory separately because the 1966 tools use the canonical
core and Timeline descriptors.

## Recording deployment evidence

For isolated runtime checks follow the [automated lab procedure](runtime_lab_operations.md#procedura-ordinaria).
The worker runs the deployer from the selected commit inside the guest.
Keep operational deployment separate.

Keep the deployment source revision and profile with the receipt and manifest.
Record runtime observations separately with the
[lab evidence](runtime_lab_matrix.md). Track open verification questions
in the [re-baseline backlog](../rebaseline_backlog.md#verifiche-runtime).
A verified transaction establishes the managed installation state for its
recorded manifest. Runtime checks need an observable session and an isolated
or recoverable user-data area. See the [Windows runtime lab](runtime_lab.md)
for the isolation boundary, evidence capture and checkpoint procedure.

On Windows, Alice can write to Documents and local AppData.
`-outputScenario` changes the scenario name only. Before generating scenarios,
verify the isolation or recovery of all write locations, including the
diagnostic file. Generate from the verified live deployment.

## Simulated tests

```powershell
python -B -m unittest discover -s tools/deploy/tests -v
```

Tests use disposable repositories, game roots and state; they never deploy to
Steam. Process detection is simulated for filesystem tests; refusal is tested
separately. Symlink tests skip when creation privileges are unavailable.
Hardlink and exclusive-temporary tests cover JSON replacement. Negative tests
cover state/journal/manifest provenance, later ownership and cross-target
refusal. Failure injection covers partial rollback copies, ready staging,
displacement, publication/verification checkpoints, retries and absent units.
Enumeration errors cover source/live/backup/staging/verification. Lock tests
cover preflight/acquisition interleaving. `-B` avoids bytecode artifacts.
The R1 regression interrupts rollback after all old payloads are staged and
verified, before displacement, changes only `journal.status` to `verified`,
checks that pending/plan/apply/verify still block a successor without writes,
then retries rollback through corroborated `restored` receipts. Additional
cases cover `rolled-back` without restoration and discordant rollback receipts.
R2 regressions interrupt after both `restored` receipts but before the terminal
journal, then corrupt only the manifest digest, remove either `completed` copy,
or make either copy discordant. They also cover disappearance of both completion
copies and a concordant authorization with the wrong mode. Refused retries must
leave both journals, all game/live and state metadata, foreign/unselected
components and the transaction inventory unchanged, and remain pending. A valid
terminal retry completes both journals without replacing live or rewriting state.
Review and commit the tool separately before a real applicable plan and
explicit adoption of an installation.
