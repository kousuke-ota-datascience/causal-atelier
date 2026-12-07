# S02 — Workflow / Control Plane detailed audit

## 1. Scope and source identity

Initial template baseline: 47bfd6c2fd9dc2fc5e7c85bb03630c124c689413. Prior baseline: 82ea702021ce453a4e3f32bf4c5a8a6f36621daa. Old E11: b19f685d8f464a06dadbc2afd976c108b491bc38 (archive/ariadne_mvp_e11). See [historical index](combined_review_index.md) and [archive reference](g01_archive_reference.md). Working branch prototype/ariadne_mvp.

Notion sources read: [PSD-0006](https://app.notion.com/p/42ee5855be3981a49113ff038d026408), [11/24 authority](https://app.notion.com/p/422e5855be398113aa05cf0da8631080), [11/30 verification cost](https://app.notion.com/p/427e5855be39807991f3ff90a86d2f60), [12/05 redesign](https://app.notion.com/p/42de5855be3981789370f9782c1e929f), [11/25 triage](https://app.notion.com/p/422e5855be3981dfb424c9dd2e8e6533), [11/23 blocking](https://app.notion.com/p/421e5855be3980659258f17aa0b9c85a). Issue #26 and latest Owner direction supersede historical implementation timing and fork scope. No Notion edits.

Template T = sibling agentic_enhancement_workflow_template. E = archived E11 instance. Inspected root/Appendix, 00/10 guides and affected contracts, 20/30 canonical reports, 40 guide, all seven role prompts (targeted portions), readiness specification and full validator / parser / instantiator source, naming tool, manifest structure. This is focused design audit, not full semantic review of all 71 manifest files or all archived Gate contracts; bulk fetch attempt exceeded connector call limit. No actual local E11 execution.

## 2. Confirmed or directly inferred defects

| ID | Evidence (at initial template baseline unless E specified) | Classification / action |
| --- | --- | --- |
| F01 | E 06 line 9 and 07 line 11 retain DRAFT/NOT_FROZEN; E Assembly line 726 and Test line 488 still use historical status; Owner 268 and 270 explicitly override. T preflight AGENT_EXECUTION_READINESS §4 checks 6/7; validator main tests normalized status == FROZEN for both. | Observed G01 false stop and source-confirmed mechanism. Remove literal eligibility checks from all roles in coherent migration. |
| F02 | T validator does not resolve Owner approval evidence, contract object, content identity, or exact authorized role. It returns READY_FOR_AGENT_EXECUTION if its four axes pass. T 06/07 skeletons initially said FROZEN. | Static counterexample: metadata-compliant but unapproved artifacts can pass validator (not an observed unauthorized execution). Owner record and freeze identity mandatory; do not merely weaken F01 check. Skeleton now draft. |
| F03 | T 06/07 header CONTROL_SHEET_PATH and root README/Appendix/Structure v0.05 say no mutable state sheet. E records 268–270 require repeated role-specific decisions. | Redundant/contradictory authorities. Remove stale control sheet references; use existing 06/07, one Gate approval record, existing evidence. No aggregate status ledger. |
| F04 | E record 273 explicitly says approval/evidence-only descendants do not require new Freeze; record 270 compares frozen 07 blob at three commits. E record 272 shows true 06/07/09 amendment. | SHA itself useful. Separate dependency closure from actual candidate commit and evidence commit; apply scoped invalidation, no HEAD-equality as approval. |
| F05 | T root README Step4 freeze before Step5 mode and Step6 Pxx, checklist items 7–9 repeat; T validator checks required Pxx only at runtime. PSD-0002 historical corrective commits. | Confirmed order defect. Fixed in 91fd77b0c3d0880520506a9e2c1c186a79fb5f4f. |
| F06 | T 06 template uses Active Gate instead of Gate, no Depends on or Required packages; 07 uses Active Gate; Pxx Self-containment value includes prose and Information isolation missing. Validator expects exact Gate, Depends on, Required packages, MUST/MUST. | Static materialization mismatch. Aligned metadata and draft defaults in 91fd77b. No runtime test yet. |
| F07 | T README_00 §4 conditional Architecture Review; root Step1/Step2 don't previously specify Owner decision → effective snapshot → traceability → freeze. PSD-0003. | Sequence clarified in 91fd77b, retain separately approved product promotion timing. |
| F08 | T instantiate_agent_entry_prompts.py copies every file in prompt directory, checks fixed placeholders there only; validator checks selected prompt only; no full instance materialization check. PSD-0004. | Source-confirmed scope gap. Validate actual required instance artifacts at authoring once, then minimal runtime checks; classify placeholders by fixed/runtime/authoring. |
| F09 | T contains 31 blocked repair, but PROMPT_BY_MODE/RUNTIME_BY_MODE omit it; instantiator copies it unconditionally; PSD-0005 shows undesired E10 route; E11 does not instantiate 31. | Distinguish conditional generic repair from E9-specific content; explicit policy at instance creation; only activate if allowed, validated route and scope. |
| F10 | T Appendix §1.4.5 normalizes PACKAGE_READY outcome → PACKAGE_COMPLETE report, Assembly earlier § checks PACKAGE_READY but managed v0.04 uses State: PACKAGE_COMPLETE. Status report template uses Execution status rather than State. check_package_dependency scans every packages/*.md including checkpoint/progress. | Confirmed document/schema mismatch, possible multiple resolver matches. One canonical status filename+State, checkpoint distinct, no raw outcome routing. |
| F11 | Validator check_gate_pass_dependency uses highest Trial with 999 and PASS string, no run/candidate/contract identity or supersession check; no candidate/assembly checks; no invalid trial format failure after normalize_trial returns None; orchestrator mode not explicitly checked; branch lookup failure warning. | Static false-ready risk. Explicit identity, role preconditions, dependency proof, malformed IDs fail closed. Do not claim current tool validates all readiness. |
| F12 | T metadata parser scans any matching line, repeated conflicts fail, formatting tolerant. It does not support arbitrary E11 combined fields/table status; E 06 Gate ID and combined Execution Mode/Required packages differ. | Preserve strict parser; canonical metadata separate lines in new instance; no arbitrary historical parsing or guesses. |
| F13 | T normal Pxx only, no delegated design input/update rule; 30 snapshot class Planning/Decision; E detailed design covers public and internal contracts in same documents. | Extract upper constraints into protected closure, internal design is mutable input/output; A/B same role. |
| F14 | E Owner 269/270 record baseline reproduced dependency FAIL and out-of-scope frontend, independent reconfirmation required. T 07 §7.1 primary test layer policy already exists. | Retain risk-based layered selection, add explicit raw result/disposition and residual debt. Do not conflate same first assertion with no regression. |
| F15 | E T3 runner, registration, preflight summary, stop archive exist. Notion 11/30 distinguishes estimated warm/cold and formal route; E 274 holds scientific design, 999 BLOCKED. | Reuse independent runner pattern, separate prospective registration, role grant, execution identity. Cold/warm equivalence and batch/parallel deferred until evidence. No E11 scientific threshold change. |

## 3. Earlier seeds disposition

- [PSD-0002](https://app.notion.com/p/3e7e5855be398183898fc28dfe60cf66): confirmed in common template; authoring order repaired, runtime acceptance test remains.
- [PSD-0003](https://app.notion.com/p/3e7e5855be398169a59fc68f37738757): sequence ambiguity addressed without adding Gate; snapshot/canonical promotion distinction preserved.
- [PSD-0004](https://app.notion.com/p/3e7e5855be39812eababe5c932a3bcf2): existing tools only cover prompt materialization; integrate role-aware instance validation in S05.
- [PSD-0005](https://app.notion.com/p/3e7e5855be39817fac86c4bb182a3430): conditional 31 activation/exclusion required, not blanket deletion of useful repair route. S05.
- #11 test migration and #27 directory architecture are separate scope.

## 4. Disposition of existing machinery

| Component | Decision | Rationale |
| --- | --- | --- |
| 00/03/04/05 + approved snapshot | retain / revise | upper contract / traceability; freeze only normative dependency closure |
| 30 detailed design | revise | stock design, mutable internal input and output, no flow status |
| 06/07/Pxx | retain / revise | primary semantics and independent acceptance, remove mutable approval fields |
| 02 concept approval / 09 amendment / 80 amendment history | retain | distinct purposes; no duplicate live state |
| Owner per-stage exception memos | replace for new instances | one Gate-specific current authorization record, Git retains old versions |
| Control sheet / per-stage HEAD status | remove stale references | no aggregate progress sheet |
| Gate/Package/Trial, status/checkpoint/Completion/999 | retain, normalize | evidence ownership and restart boundaries already useful |
| P00, architecture review | conditional | useful authoring, not execution authority |
| 31 blocked test repair | conditional | only if instance explicitly enables with bounded test-side grant |
| Separate resolver daemon/database/new manifest | not adopt | extend existing readiness tool with small pure helper, Git tree identity |
| New generalized scientific runner | deferred | existing E11 independent runner evidence; generic implementation need not precede specific preregistration |

## 5. Closure

S02 focused findings sufficiently ground the proposed implementation design; full changed-document consistency review, regression executions, actual independent role validation and runner environment verification remain S04–06. No claim that all WF issues were reproduced. Initial authoring order/metadata fixes pushed separately in 91fd77b. The detailed target rules are in [workflow basic design](workflow_basic_design.md).