# Issue #26 — Workflow reengineering

Branch: prototype/ariadne_mvp. State: RELEASED (issue26-v1). No new G01 execution or product changes authorized by this record.

- [Initial audit and disposition](initial_audit.md): WF-01–15 and next steps.
- [Archive reference](g01_archive_reference.md): pinned historical evidence.
- [Combined review index](combined_review_index.md): generated archive navigation.
- [Workflow design candidate](workflow_design_candidate.md): proposed target process and regression cases.

WF-09 review navigation and pre-freeze authoring order/readiness metadata fixes have been added to the current template. New authority/runtime rules are NOT ACTIVE pending coherent migration and verification. Issue #26 remains OPEN. No formal Enhancement ID assigned.

## Continued work

- [S02 detailed audit](detailed_audit.md) — current rules, concrete mismatches, prior Seeds 0002–0005, disposition.
- [S03 basic design](workflow_basic_design.md) — implementation specification for approval/identity, delegated design, verification and migration.
- 91fd77b0c3d0880520506a9e2c1c186a79fb5f4f: safe pre-freeze authoring sequence and metadata fixes. No runtime validation executed.
- Next: coherent S04/S05 implementation; all new execution/approval rules remain NOT_RELEASED.

## S04/S05 progress

- edbb19467489cb675917b4799885e90da777cb56: seven design/contract/evidence templates updated for delegated DD, independent verification, regression disposition and long-running verification; manifest entries refreshed.
- [Authority component implementation and tests](implementation_candidate/README.md): staged and developer-tested (9 tests); not integrated or released.
- Next: canonical metadata and readiness/prompt integration, independent tests, release. Do not launch new G01 on partially migrated template.

- ba09e28259cca9359835760ada0800e17db3a781: staged canonical evidence and write-scope helpers. Developer fixture suite: 15/15 PASS; not runtime integration or independent acceptance. Next migrate report header/locator definitions, authority record generation and role-aware readiness as a coherent change. Release remains NOT_RELEASED.

## Unified implementation migration

The integrated candidate is now located in the common template, not a parallel toolchain. Intermediate code/schema and prompt commits: 5bfa8eb149c5dd3b27e6ee46df064aa043ab46d4, fac8dc72eaa4e4cfa48e5a60b216d8c37b599176. They are published together with the aligned root guides. Staging source copies removed from current tree; exact tested history is retained. [Developer evidence](implementation_candidate/README.md). Developer suite 38 PASS, no independent acceptance. New workflow version candidate issue26-v1 NOT_RELEASED; no new G01 grant, trial or product changes. Next S06: independent review, actual instance/remote and normal/exception routes, role separation, A/B, regression dispositions, runner exit/disconnect/recovery, AC traceability. S07 release and G01 handoff remain pending.

## S06 continued verification

- 7c9d45f8d711f5e094020b2e15db88961a14c1d8: five adversarial findings corrected; 10 added tests.
- [S06 verification record](s06_verification.md): baseline 38 + adversarial 10 + POSIX runner fixture 6 = 54/54 PASS; no independent acceptance or real formal G01 execution. NOT_RELEASED.

- db8d623ddada61e08a65151fc398d660bbeeafa8: local stale checkpoint recovery and regression contrast, all decision locators protected.
- 03fdd483aa1dc46600428381671570171a73caea: bounded fixture lifecycle and aligned upper/05/09/80 docs.
- [Issue AC traceability](acceptance_traceability.md) and [independent reviewer handoff](independent_reviewer_handoff.md): 74 current non-Runner tests PASS; seven revised lifecycle cases separately PASS. Static actual prompt/report checks complete; independent acceptance and actual environment integration remain required. No release or new G01 execution.

- [S06 published-template execution](s06_published_template_verification.md): exact-source actual materializer/contract/report integration; three baseline historical-decision routing defects reproduced and fixed, 9/9 new tests PASS. Actual authenticated target remote and separate Reviewer remain outstanding; prior aggregate suite must be rerun against changed code. NOT_RELEASED.

- Current-version developer regression complete: 90 distinct passing cases (81 existing + 9 actual-template integration), split execution; see [S06 verification §9](s06_verification.md#9-complete-developer-side-regression-of-the-current-candidate-2026-12-08-jst). Independent Reviewer and authenticated target checkout remain the release blockers.

## Owner-approved branch boundary (2026-12-08 JST)

Owner accepted completing Issue #26 before branching for ENH-E11 replanning. Keep common workflow/template changes on `prototype/ariadne_mvp`. Preserve `archive/ariadne_mvp_e11` at b19f685d8f464a06dadbc2afd976c108b491bc38. Owner-confirmed new branch name: `feature/ariadne_mvp_e11_v2` (name fixed on 2026-12-08 JST; branch not yet created). This is a branch/sequencing decision, not a waiver of independent review or authorization of G01 execution.

Execution order: (1) finish S06 current-version regression, independent Reviewer and authenticated checkout evidence; (2) resolve mandatory findings, establish accepted workflow release and record exact full release SHA on prototype; (3) Close Issue #26 after acceptance and release/handoff readiness; (4) create the new feature branch from that exact release SHA (never from archive or a moving unverified HEAD); verify the new ref; (5) on feature only, establish distinct Run ID/work root and re-evaluate reuse of historical requirements/basic design; re-author ENH-E11-specific contracts and independent verification conditions as needed before new G01 approval. Subsequent common-template defects are handled on prototype and incorporated after impact review; no silent instance migration. Do not create the new branch or write new G01 contracts while Issue #26 remains NOT_RELEASED. Existing archive grants and candidate evidence remain historical.

- 2026-12-08 JST: Owner confirmed the exact new branch name. [Reviewer execution entry](independent_reviewer_handoff.md#reviewer-execution-entry-approved-name-confirmed-2026-12-08-jst) now specifies the actual checkout check, test commands and review output for a separate authenticated session. Independent execution remains NOT_STARTED; chat-local GitHub DNS failure (exit 128). No new G01 or branch creation before release.

## Scoped closure (Owner approved 2026-12-08 JST)

[Scoped closure decision and focused verification](scoped_closure.md) is the current continuation instruction; the original independent review is retained. Correct R1 and the Python portability defect; use the approved R2-R5 scope, reuse unaffected independent evidence, and run only affected independent checks. Release remains pending those checks and routine closing.

## Release disposition (2026-12-08 JST)

[Release and ENH-E11 restart handoff](release_handoff.md) supersedes prior pending release/independent recheck status. Owner-approved scoped closure plus focused author-side checks complete; original independent FAIL remains historical, with no new independent verdict. Release version issue26-v1. Issue #26 records the full release SHA and closure; new feature branch is created from that exact release commit only after Issue Close. No G01 coding/science authorization.
