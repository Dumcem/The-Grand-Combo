# AGENTS.md

See the [fork documentation index](docs/README.md) for technical references.

## Shared Workspace context and source routing

This repository is part of **Thomas – Shared Workspace**.

Before undertaking substantive project work, consult the following persistent sources when accessible:

- [PROJECT HUB – Victoria II / The Grand Combo](https://docs.google.com/document/d/1Emgb7R5rbDqzZiqAtLA0v5lsDwHwfasDcOpZUfH6TUU/edit) — project orientation, current decisions, active constraints, open workstreams, and pre-implementation material.
- [REGOLE OPERATIVE – ChatGPT, Drive e GitHub](https://docs.google.com/document/d/1d0v_SgcG_F0QP86pF60lFs4mdMqvQ58cyym-e_zrIKk/edit) — shared rules for source ownership, collaboration, ChatGPT–Codex routing, and persistent changes.

Apply the following source hierarchy:

- **Repository:** authoritative for actual implementation, mod files, configurations, and formalized technical documentation. Read this `AGENTS.md` and relevant repository documentation.
- **Project Hub:** authoritative for current project-level decisions, constraints, and workstreams not yet formalized in the repository.
- **Shared Workspace operating rules:** authoritative for cross-project organization, source routing, and collaboration procedures.

Do not duplicate canonical content across these sources or treat chat history, previous task summaries, or outdated project snapshots as authoritative.

Do not assume that a Codex session inherits ChatGPT Project instructions or has access to Google Drive. If a required source is inaccessible, explicitly report the limitation, distinguish verified information from unavailable context, and avoid inventing or silently substituting its contents.

When work is delegated by ChatGPT, use the explicit task mandate for scope and objectives, but independently verify the relevant canonical sources whenever accessible.

## Project Alice compatibility policy

- The supported runtimes for this fork are Victoria II 3.04 (`v2game.exe`) and the explicitly qualified and adopted checkpoint `7a0d9023` of `Dumcem/Project-Alice:tgc`. Official Project Alice 1.3.0 is a historical reference. Changing either target requires an explicit project decision and relevant compatibility checks.
- When implementing or reviewing changes to scripts, triggers/effects, defines, technologies, inventions, units, buildings, economy, AI, GUI/GFX, mod loading, or other engine-facing data, consider both supported runtimes. Prefer shared constructs and use existing deployment overlays or configuration when runtime behavior must differ.
- Keep mitigations that serve a functional requirement on the supported runtimes. Retire mitigations needed only by previous Alice versions after a targeted review verifies the restored behavior. Record these removals as intentional fork differences with their provenance and reassessment conditions during upstream synchronization. `has_global_flag = project_alice` identifies the engine family.
- A construct being accepted by the Project Alice parser is not sufficient evidence of compatibility. Check whether relevant fields and mechanics are actually implemented and used by Alice; recognized-but-discarded fields must not be relied upon for gameplay behavior under Alice.
- When Project Alice does not implement a Victoria II mechanic used by the mod, either provide an Alice-compatible equivalent when practical or explicitly document the remaining behavioral divergence. Do not silently treat ignored behavior as equivalent.
- Address confirmed defects at the layer where they originate. For defects attributable to Project Alice, review relevant issues, pull requests, commits, and source changes against the affected compatibility target or adopted checkpoint. Record fixes already merged into development, their expected effect on the mod, the evidence and remaining limits, and the condition for reassessment.
- Explicitly assess whether contributing to Project Alice would be preferable to a mod workaround. Consider benefits for this and other mods, scope, complexity, regressions, maintainability, verification, and related work already underway. Keep any mod workaround proportionate and reversible, and document the conditions for its removal.
- Obtain explicit authorization before adopting a different engine checkpoint or changing a supported runtime, modifying the engine, creating a fork, preparing an external patch for application or submission, or opening an external issue or pull request. Investigation, documentation, and an assessment of a possible contribution do not authorize those actions.
- Compatibility means that the mod remains valid and functionally coherent on the supported runtimes. Intentional engine differences can produce different simulation results.
- Verify changes affecting engine compatibility under the [runtime verification policy](#runtime-verification-policy). Treat concrete compatibility regressions as implementation regressions and address them before closing the change.
- After upstream TGC synchronization, consider Project Alice compatibility as part of the mandatory regression review together with core/1966 synchronization.
- If preserving the supported runtimes requires a substantive gameplay or design compromise, report the conflict and obtain a project decision before proceeding.

## Savegame compatibility policy

- Backward compatibility with savegames created by earlier versions of the mod is a best-effort convenience, not a development requirement or a guarantee.
- Preserve existing savegame compatibility when doing so is straightforward and does not introduce meaningful complexity, maintenance burdens, technical debt, or compromises to gameplay and implementation quality.
- Do not introduce or retain legacy code paths, compatibility shims, migration mechanisms, redundant events, obsolete structures, or other workarounds solely to keep older savegames usable when a cleaner implementation is preferable.
- Fixes, refactoring, balance changes, and new mechanics may intentionally invalidate older savegames when justified by the long-term quality and maintainability of the mod. Avoid unnecessary incompatibilities, but do not distort development priorities to prevent them.
- Players wishing to continue an existing campaign may retain and use the corresponding older mod version rather than expecting to migrate their savegame to every subsequent release.
- When a change is known to invalidate older savegames, document that consequence where relevant. Historical savegames may still be used for debugging or regression analysis without implying an obligation to maintain their compatibility.
- This policy concerns compatibility across mod revisions. Apply the Project Alice compatibility policy above independently.

## External engine research references

- When an investigation depends on Victoria II engine behavior, Project Alice compatibility, or other opaque mechanics, consider relevant public technical research when it can materially improve accuracy or avoid duplicating work. This may include reverse-engineering studies, engine-extension or patch projects, diagnostic tooling, and reproducible experiments.
- Initial non-exhaustive references are [Victoria2-Reverse-Engineering](https://github.com/maxioten/Victoria2-Reverse-Engineering) and [CreatineCore / V2DLL](https://github.com/artyom-kuznetsov/V2DLL_Victoria-2-Extension). Discover and assess other relevant projects as they appear; inclusion here is not an endorsement or a permanent assertion of validity.
- Before relying on external findings, check their provenance, evidence quality, applicable executable/version and patch state, maintenance and reproducibility. Separate observations of original `v2game.exe` from modified engines, third-party patches, Project Alice behavior, inference, and unresolved hypotheses. Revalidate material conclusions for the supported runtime targets as appropriate.
- Consultation does not authorize installing or incorporating external binaries, DLLs, patches, or code. Respect applicable licenses and legal constraints; keep proprietary game binaries out of the repository. Record consequential findings, citations, uncertainties, and applicability in the relevant technical documentation.

## Local deployment policy

- The Git working copy is the authoritative edit surface. Do not develop or maintain managed TGC components by editing the live Victoria II installation directly.
- Deploy managed components from the repository to the live Victoria II installation with `tools/deploy/deploy_tgc.py`, following `docs/deployment/local_deployment.md`. Do not replace this workflow with manual copy, synchronization, or ad-hoc file deletion.
- Use the normal deployment lifecycle `plan → apply → verify`. Review the plan before applying it, and treat a failed or recovery-required transaction according to the deployment tool's documented recovery procedure rather than repairing its state manually.
- When source changes must be exercised or validated in a runtime, deploy the intended repository state through the deployment tool first so the live installation corresponds to the source under review.
- For a new Project Alice scenario check, generate the scenario from the verified deployment of the revision and profile under review. Existing scenarios and receipts can support a conclusion when their engine, inputs and relevant dependencies still match the question.

## Runtime verification policy

Choose checks that provide the most confidence for the time, resources and quota they consume. Use the applicable level without creating a separate approval or classification step for routine changes.

1. **Minimal.** Review the diff and use syntax or targeted checks for simple corrections and documentation.
2. **Ordinary.** For normal script changes, review the engine and script contracts, run pertinent deterministic regressions, verify the effective compositions and reuse applicable evidence.
3. **Scenario.** Use verified deployment, scenario generation and scenario loading when a concrete compatibility risk remains after cheaper checks. Record generation and loading separately.
4. **Full.** Extend the lab, build and test the relevant profiles when justified by engine changes, substantial integrations or a significant checkpoint. Reuse applicable builds and fixtures.

- Use the [automated runtime lab](docs/deployment/runtime_lab_operations.md#procedura-ordinaria) by default within its [qualified scope](docs/deployment/runtime_lab_matrix.md#lab02). Delegate deterministic steps to its autonomous worker so progress survives interruptions in Codex supervision. Reserve manual procedures for diagnostics, justified exceptions and unsupported operations.
- Before repeating interrupted work, check active sessions, checkpoints, evidence and recoverable artifacts. Reconnect or recover first. Reuse baselines, scenarios, fixtures and evidence when their applicability is verified.
- Briefly state the specific risk that warrants level 3 or 4. Share evidence across Core and Timeline when the relevant effective inputs and dependencies coincide. Group nonurgent scenario checks at meaningful checkpoints and record the pending check, revision and risk. Run checks needed to prevent a concrete regression before closing the change.
- A campaign run establishes a different kind of evidence. Apply the Project Hub's stricter rule on live tests. Before running a campaign on Victoria II or Project Alice, record the concrete question that source review, static analysis, regressions, fixtures and scenario checks cannot answer, and why the campaign is necessary. Limit indispensable runs to the required profiles, interactions and repetitions. Do not assign playtesting to the user.

## Re-baseline verification policy — temporary

- The general technical and balance re-baseline continues. Use [the backlog](docs/rebaseline_backlog.md) for open technical work and [the upstream delta register](docs/upstream_delta_register.md) for the synchronization baseline.
- Treat existing fork changes, prior fixes, audit conclusions, validation results, documentation claims, and legacy AI-generated work as evidence to be re-evaluated, not as proof of correctness.
- During the re-baseline, validate the implementation from first principles where practical. Do not preserve a previous conclusion solely because it is already implemented, documented, tested, or reported as passing.
- Audit the audit tooling itself. Review validator and audit code, parsing assumptions, rulesets, coverage, thresholds, reference values, balance targets, and other parameters used to decide whether content is valid or plausible.
- A validator passing is meaningful only after the relevant validator logic and its reference assumptions have themselves been reviewed to an appropriate level of confidence.
- Reassess historical fixes individually. Confirm the underlying defect, the correctness and completeness of the fix, cross-file consequences, and compatibility under the Project Alice compatibility policy before treating the fix as trusted baseline.
- Use current project capabilities and evidence to improve or replace earlier methods where they are incomplete, weakly justified, or obsolete. The purpose of the re-baseline is to reconstruct confidence from the foundations rather than inherit it.
- This policy is scoped to the current re-baseline phase. When the re-baseline is formally completed, review this section as part of the closing checkpoint: remove phase-specific instructions and retain or reformulate only principles that remain useful for normal ongoing development.

## Upstream-first synchronization policy

- Use the original TGC as the reference implementation and adopt upstream updates by default.
- Keep fork differences only as intentional, justified fixes, improvements, extensions, compatibility adaptations, or approved customizations. A gameplay change or an existing fork difference alone does not justify excluding upstream behavior.
- Resolve conflicts from the upstream implementation and reapply justified fork changes. Preserve verified fork fixes and upstream improvements, including in files Git combines automatically.
- Trace intentional differences from upstream commit and behavior through the fork change, its rationale, and its verification. Demonstrate actual incompatibilities and address them where practical.
- Apply the Project Alice compatibility policy above during upstream synchronization.
- Record the synchronized revision and active exceptions in [the upstream delta register](docs/upstream_delta_register.md). Record enduring evidence from closed checkpoints in [the reconciliation history](docs/upstream_reconciliation.md).

## Narrative localization policy

- For local fixes and upstream contributions, preserve existing narrative localization and its authorial tone. Change wording only as needed for factual and functional consistency. Unambiguous typos and errors in spelling, grammar, punctuation, translation, historical or factual claims, and descriptions of implemented behavior may be corrected without separate authorization when encountered in the work at hand. Standalone editorial, stylistic, or narrative rewrites require their own justification and authorization. Preserve immersive prose unless the task explicitly calls for a technical description. Add localization where genuinely new content needs it.

## Upstream contribution policy

- Confirmed bugs should be fixed and validated in this fork without waiting for acceptance by the original/upstream TGC project.
- For every change, consider whether it could also benefit the original/upstream TGC independently of this fork's customizations. This includes confirmed bug fixes, typo and localization corrections, consistency fixes, and generally applicable improvements; upstream relevance is not limited to functional defects.
- When a change is generic to TGC rather than specific to this fork, retain the validated change locally and separately mark it as a candidate upstream contribution.
- For each plausible candidate, explicitly assess whether preparing an upstream pull request is worthwhile, briefly stating the recommendation and any reasons to defer or decline. Assessment alone does not authorize creating or submitting an upstream pull request; obtain explicit user approval first.
- Previously implemented generic fixes must be re-evaluated during the re-baseline before being proposed upstream; prior implementation alone is not evidence that the fix is correct.
- Prepare upstream contributions as minimal, clean patches separated from fork-specific customization whenever practical.
- Verify contributions against the original TGC project's supported runtimes. Before retiring a mitigation made redundant by the adopted engine, assess whether it still helps TGC upstream. Preserve its provenance, evidence and candidate status when applicable, and propose it when authorized. Local retirement can proceed before upstream acceptance. Reassess upstream removal when an equivalent official fix reaches the relevant upstream targets. Keep upstream mitigations independent of the Dumcem engine and of detection of temporary differences between the forks.
- Keep TGC and Project Alice contributions independently applicable. A mitigation can benefit upstream TGC while the preferred Alice fork has an engine fix. Generic TGC contributions must work without the Alice fork. Follow submitted PRs for both projects during normal work.
- Upstream review or acceptance must not block continued use of a validated fix in this fork. If upstream later implements the same fix independently, compare the implementations deliberately rather than merging or duplicating them blindly.

## Instruction and documentation lifecycle

- For procedural obstacles, tooling defects, repeated manual work and reusable solutions, distinguish reproducible faults, procedural errors and transient environmental issues. Weigh prevention and reuse against frequency, time, quota, reliability and repeatability. Make proportionate authorized improvements to tools, tests or canonical procedures. Verify integrity, security and provenance controls remain effective. Record broader proposals for supervision and separate authorization. Report lasting prevention and remaining gaps at handover.

- For each technology branch, apply all three reviews in [05-D05](docs/technology_design.md#05-d05--motivazioni-per-famiglia). Assess the specification against design decisions before implementation and check implementation conformity and functional behavior on each supported engine. Report all three judgments at closeout.
- Keep the rationale for significant design decisions current by functional family and stable ID. Follow [05-D05](docs/technology_design.md#05-d05--motivazioni-per-famiglia) for evidence, quantitative derivation, alternatives and reassessment.

<a name="instruction-lifecycle-policy"></a>

- Keep current documentation focused on applicable state, contracts, procedures, and decisions. Update information in place, remove superseded statements, and avoid duplication. Preserve historical evidence when it supports reproducibility, regression prevention, synchronization, or an unresolved decision. Use Git history for superseded material when sufficient.
- Keep persistent agent instructions limited to rules that still affect future work. Phase-specific policies must be clearly identifiable and reviewed when their phase closes; remove obsolete instructions instead of allowing AGENTS.md to accumulate historical workflow.

## Closeout and handover

- Make completed repository changes traceable to a Git revision. Check the working tree for unintended pending changes and, when publication is authorized, verify that the intended remote ref matches the local revision.
- Preserve the evidence needed to reproduce results and prevent regressions. Record unresolved defects and incidental findings in the appropriate technical documentation with their severity, evidence, impact on ongoing work and conditions for reassessment. State which relevant checks were skipped and the limits of the conclusions.
- Apply the Shared Workspace operating rules on work artifacts and cleanup. Scale these checks and the handover record to the scope and impact of the work.

## Validation trigger policy
The following dedicated 1966 checks apply independently of the verification level. Run them from the repository root only when the current task includes:

- changes to files covered by the 1966 extension ruleset/tooling, or
- analysis/review requests specifically about 1966 extension validity or balance.

In those cases, run:

- `python TGC/tools/validate_1966_extension.py`
- `python TGC/tools/audit_1966_balance.py`

If the task does **not** touch/assess 1966 extension validity or balance, skip these checks.

## TGC core / 1966 timeline submod synchronization
- `TGC/` is the non-1966 core mod; `TGC_Timeline_1966/` is the 1966 runtime submod.
- Some timeline files are full override/carrier files and can mask core fixes. Generic fixes made in the submod should not remain submod-only unless there is a clear reason.
- When changing a core `TGC/` file that may have a timeline override/carrier, run or explicitly consider `python TGC/tools/check_1966_submod_drift.py`; decide whether to port the change into the submod while preserving 1966 timeline hunks, or explain why not.
- When changing a `TGC_Timeline_1966/` file that is not clearly timeline-only, run or explicitly consider `python TGC/tools/check_1966_submod_drift.py --reverse`; decide whether to port the generic part back to core without bringing 1966 content into `TGC/`, or explain why not.
- Never transfer changes between core and submod automatically: porting must be intentional, drift WARN entries require manual review, and drift FAIL entries must be fixed before proceeding.
- After syncing from the original/upstream mod, treat core/submod drift verification as mandatory. If possible, use the pre-sync commit as `<pre-sync-ref>` and run or explicitly consider `python TGC/tools/check_1966_submod_drift.py --base-ref <pre-sync-ref>` and `python TGC/tools/check_1966_submod_drift.py --reverse --base-ref <pre-sync-ref>`; CI runs both with `--fail-on-warn` for pull requests, pushes, and manual dispatches, so WARNs must be resolved by porting/adapting the change to the counterpart or clearly explaining why it should not transfer.

## If validation fails
Do not patch immediately.
First provide a diagnosis and classify the issue as:
- tool bug
- rules/doc issue
- gameplay/balance issue

## If validation passes
For runs required by the validation trigger policy, report:
- validator result
- FAIL/WARN/INFO counts from the audit
- PRIORITY SUMMARY
- RECOMMENDED PLAYTEST FOCUS
