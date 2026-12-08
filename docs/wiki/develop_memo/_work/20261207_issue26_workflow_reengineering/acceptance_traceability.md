# Issue #26 Acceptance traceability — S06 review candidate

Status: NOT_RELEASED / INDEPENDENT_REVIEW_REQUIRED. Reviewed implementation baseline 03fdd483aa1dc46600428381671570171a73caea. This is developer-side evidence mapping, not an independent acceptance decision. No checkbox in issue #26 is asserted as independently accepted. Scope excludes product work, new ENH-E11 G01 execution, #11 test migration and #27 directory reorganization.

Evidence abbreviations: AUDIT = detailed_audit.md / initial_audit.md / workflow_basic_design.md; ARCHIVE = g01_archive_reference.md / combined_review_index.md; TEMPLATE = common agentic_enhancement_workflow_template at baseline; TESTS = S06 developer test observations in s06_verification.md; INTEGRATION = test_readiness_integration.py; ADVERSARIAL = test_issue26_s06.py; RUNNER = test_runner_lifecycle.py. All tests here use synthetic inputs and synthetic Owner approvals. Current non-Runner suite 74/74 PASS (14.198s); revised Runner 7 individual cases PASS, split across two invocations after tool timeout. Historical combined 54/54 PASS applied to earlier code, not final candidate. Separate reviewer has not yet run.

Legend: D = documented / implemented; F = developer fixture or static evidence supports criterion; R = outstanding independent or execution-specific evidence. "F" is not formal PASS. A decision not to adopt Warm/batch/etc is not an empirical equivalence result.

| # | Issue acceptance criterion (condensed, original order) | Evidence / disposition | State |
|---:|---|---|---|
| 01 | Archive full SHA, candidate, version, approvals, evidence, decision and residual dependencies traceable | ARCHIVE; archive branch b19f685d8f464a06dadbc2afd976c108b491bc38 unchanged; original archive checksums not independently rehashed | D/F; R independent audit |
| 02 | Preserve historical decisions/evidence | ARCHIVE; branch and prior trial identities retained, no product or archived file changes | D/F |
| 03 | All WF-01–15 current rules, basis, decision, rationale | AUDIT and design candidate; implementation and test records | D; R final reviewer coverage |
| 04 | Common A/B workflow | 04 design revision, 30 stock DD, 06/Pxx, entry prompts | D |
| 05 | Upper constraints, delegated scope, Owner decision boundary | 05 review, 06/Pxx, authority guide and coding prompts | D |
| 06 | A create DD and synchronize with implementation | ADVERSARIAL toy A source/design fixture, Git scope + behavior assertion | F; R independent Agent scenario |
| 07 | B revise existing DD within delegation | same toy B fixture; actual scoped Git delta and unchanged public behavior | F; R independent Agent scenario |
| 08 | Upper contract changes escalate | ADVERSARIAL upper change rejected; coding prompts require explicit escalation | D/F; R observe separate agent behavior |
| 09 | Separate independent oracle/expected values/AC change authority | 07, Protected inputs, coding/test role scopes, write checks | D/F; R review actual closure and operator role segregation |
| 10 | Unique authority for contract/candidate/evidence/mutable grants | 05 schema + readyness, canonical reports | D/F |
| 11 | Old DRAFT with effective approval | test_gate_authority, INTEGRATION, actual Git fixture | F |
| 12 | Unapproved execution stopped | FROZEN without grant, invalid/revoked grant cases | F |
| 13 | Admin-only update retains approval | authority fixture report-only commit, Candidate management update | F |
| 14 | Substantive change invalidates required evidence/grant | protected blob/tree/mode/deletion, candidate and stale checkpoint/999 cases | F |
| 15 | Minimal IDs resolve contract, grant and candidate on start/resume | fixed prompt identities, role CLI, integration, scoped reopening | D/F; R actual instance and remote checkout |
| 16 | Ambiguous/unresolved target blocks | malformed/duplicate header, missing grant/report, invalid trial/package, wrong remote | F |
| 17 | Local blocking and escalation defined | 06/Pxx, Appendix §5.1, 31, formal 08/09, ADVERSARIAL local recovery | D/F |
| 18 | Pre-contract consistency/compatibility aligns upper rules | 05 review, authoring sequence, schema closure and DAG checks | D; R review real contract application |
| 19 | combined_review navigation disposition | ARCHIVE index and common snapshot guide; existing paths retained | D/F |
| 20 | Verification layer guarantee/evidence/independence | 07 guarantee-driven matrix and Browser E2E policy | D; R independent semantic review |
| 21 | Baseline failure, new regression, environment missing, not verified contrast | ADVERSARIAL actual assertion return codes [1,0] vs [1,1], missing dependency; not-run/out-of-scope reasoned not fabricated | F; R independent disposition review |
| 22 | Cold/Warm equivalence requirements; evidence if Warm adopted | 07, root and Appendix; Warm NOT_ADOPTED_PENDING_PAIRED_EVIDENCE; preserve Cold | D; no Warm substitution authorized |
| 23 | Scientific failure blocks formal acceptance | INTEGRATION synthetic 999 FAIL blocks Test and downstream; mandatory violation semantics in 07 | F routing; R independent science verdict scenario |
| 24 | Long runner separation and evidence retrieval | 07, Appendix, science mode, test-only POSIX lifecycle | D/F |
| 25 | Normal, abnormal, disconnect runner evidence | RUNNER actual subprocess, exit, ledger, detached launcher, resume, watchdog; split observations; no real VM or product runner | F; R independent/target environment review |
| 26 | Formal path budget and stop rules | 07 preregistration/CPU-wall-RSS/pilot and stop rule; no ENH-E11 pilot run here | D; per-run numerical budget deferred to actual G01 preregistration |
| 27 | Batch/persistent/parallel decision evidence | WF-12/15 conditional disposition: do not change existing method execution route without measured equivalence/cost; no invented measurements | D; adoption deferred until actual validated pilot |
| 28 | Canonical workflow, templates, prompts and tools aligned | integrated commits and S06 fixes, actual 7 prompt static checks/4 report header checks, active manifest 83/83 paths | D/F; R actual full instantiation, semantic review |
| 29 | Self-contained affirmative instructions, authority boundaries reviewed | root/appendix/00/06/Pxx/07/09/80, 7 actual prompts, selected document audit | D; R independent document review |
| 30 | Representative normal/abnormal results and unverified scope recorded | S06 records incl timeouts, orphaned fixture correction, exact hashes, local/mocked distinctions | D/F; R reviewer reproduction |
| 31 | New applicable workflow version and method to establish new G01 contracts/candidate/grants/AC | issue26-v1 candidate, release/handoff procedure, no real grants; NOT_RELEASED | D; R release acceptance |
| 32 | Handoff to rerun G01 with old/new evidence clearly separated | archive and review handoff below; new Run and separate work root required, no G01 launched | D; R finalized release handoff |

## Remaining acceptance boundary

- A genuinely separate Reviewer must assess source, docs, coverage, counterexamples and results. This developer-side review is not substituted for it.
- Actual template-to-instance execution using the published template and authenticated target Git checkout/remote must be verified in an approved environment. Connector ref verification and mocked network tests do not prove a real local operator preflight.
- Formal Runner environment, failure accounting, cold/warm equivalence and budget are method-specific obligations; do not use this toy fixture as evidence of scientific acceptance or authorize changed conditions.
- Release and G01 execution are separate. No implicit use of archived G01 grants, 999, candidate, evidence or previous T3 authorization. The old G01 remains historical BLOCKED_INCOMPLETE / PROMOTION_NOT_ALLOWED.

## S06 continuation evidence (superseding affected rows, not acceptance)

At implementation commit 58a627ae34dbce83133b34a3a412fb52752532f9, actual published-template integration was executed with exact-source tools, 05/06/Pxx/07/08 and status/checkpoint/completion/999 formats, local Git checkout, local bare remote (ls-remote transport substitution only), and detached worktree Oracle. 9/9 PASS after corrections, 19.226 s. AC 15/16/17/23/28/30: additional developer fixture evidence now covers actual materialization, exact candidate routing, formal FAIL to new Trial PASS, BLOCKED continuation with NONE actual tested state, and invalid historical Test grant rejection. AC 28 actual-template instantiation is no longer merely a static check for the tested 23 input files; full independent review and authenticated target remote remain outstanding. Previous 81 tests were not rerun against this modified version. See s06_published_template_verification.md.

## Current candidate regression and approved branch boundary (2026-12-08 JST)

The earlier 81-case regression gap is closed; all 90 current cases have passing developer observations, with 31 tested executable inputs matched to the current manifest. See s06_verification.md §9 for command groups and limitations. Independent review and authenticated checkout remain outstanding. AC31/32 release/handoff boundary: complete and close Issue #26 on prototype/ariadne_mvp before creating feature/ariadne_mvp_e11_v2 from exact release SHA. New ENH-E11 authoring occurs on that feature branch only, with distinct Run/work root. No branch has been created and no acceptance checklist is changed.

Owner confirmed the exact branch name `feature/ariadne_mvp_e11_v2` on 2026-12-08 JST. Independent Reviewer execution remains NOT_STARTED; actual authenticated target checkout NOT_VERIFIED. See Reviewer execution entry in independent_reviewer_handoff.md. No change to AC or release status.

## Owner-approved scoped closure (2026-12-08 JST)

Original independent matrix 24 PASS / 2 FAIL / 6 BLOCKED retained in independent_reviewer_report.md. [scoped_closure.md](scoped_closure.md) records the current dispositions: AC08 escalation stop/report, AC09 procedural write/role boundary, AC25 independent lifecycle evidence, AC27 deferred adoption, AC28/29 focused copy correction, AC31/32 closing actions. No blanket rerun or product science test. Current status NOT_RELEASED pending targeted independent correction review and closing; unaffected independent PASS evidence remains applicable.

## Final operator disposition under revised acceptance scope (2026-12-08 JST)

See [release_handoff.md](release_handoff.md). Independent 24 PASS retained; 08/09/25/27 accepted under clarified scope and evidence; 28/29 accepted by limited correction tests; 31/32 established by release and restart handoff. All 32 accepted for Issue closure, not as a new independent PASS. Historical 24/2/6 preserved. Actual per-run scientific acceptance/deployment/authorization remains required. No new G01 executed.
