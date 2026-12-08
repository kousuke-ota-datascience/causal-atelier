# S06 independent reviewer handoff — Issue #26

Status: NOT_RELEASED. This is a review instruction, not a grant to run ENH-E11 or modify product code.

## Objective / inputs

Independently evaluate whether issue26-v1 meets [Issue #26](https://github.com/kousuke-ota-datascience/causal-atelier/issues/26). Working branch prototype/ariadne_mvp; reviewed implementation baseline 58a627ae34dbce83133b34a3a412fb52752532f9. Resolve current HEAD and compare against this baseline; subsequent commits are developer-side evidence and branch-policy records, not changes to the implementation. The latest developer regression is 90/90 distinct observations (s06_verification.md §9); independently reproduce as required. Review common template, workflow_basic_design.md, s06_verification.md, s06_published_template_verification.md, acceptance_traceability.md, g01_archive_reference.md and the archive branch. Source and tests reside in common template 40_operator_workflows/tools. Do not depend on old chat summaries.

## Required independent actions

1. Reproduce the actual current template test inventory, include test_workflow_metadata.py, all seven lifecycle cases and test_published_template_integration.py (nine cases). Pin source SHA/command/env and report exit/status separately; split bounded test runs if necessary. Confirm no test fixture process remains. Inspect actual fixture source, counterexamples and coverage; avoid treating fixture PASS as product acceptance.
2. Instantiate **actual** published template into a disposable work root in an approved checkout; use unique synthetic Run and test-only synthetic decisions, not real ENH-E11 grants. Exercise fixed identities, conditional 31 omitted/enabled, canonical metadata and all runtime roles, branch/remote (actual authenticated Git read) and write scope, protected closure, current Trial, stale upstream and scope invalidation. No product modifications or real approval issuance. Retain exact evidence/commands and cleanup. Confirm template manifest active inventory and historic _bkup exclusion. Compare real prompt/contract/report content and authority semantics. 
3. Independently exercise A new DD, B revise DD, upper contract escalation, local checkpoint recovery, contrast dispositions incl NOT_VERIFIED vs OUT_OF_SCOPE, science MUST violation -> independent FAIL -> downstream blocked. Check effective independent expected values and no Coding Agent access/changes to normative verification. Test the important negative conditions, not only intended happy path.
4. Review 07/Runner obligation and fixture limitations: independent process lifecycle, failure accounting, resource and stop/restart rules, actual controller/host separation, all required guarantees, Cold/Warm equivalence not assumed. No new G01 scientific execution. Confirm deferred route changes and direct formal FAIL consolidated single limitation are explicit and do not create silent fallback. 
5. Assess each AC in acceptance_traceability.md against actual Issue. Produce an independent PASS / FAIL / BLOCKED disposition for workflow only, with per-criterion evidence, defects, residual dependencies and required corrections. If unavailable environment/role/inputs prevent a valid conclusion, record BLOCKED; do not lower criteria or declare PASS merely from developer test count.

## Release and G01 handoff conditions

If required independent workflow review and evidence are accepted, freeze a new applicable workflow version (issue26-v1 candidate until release), regenerate manifest, record exact release commit and approved scope. After accepted release on prototype/ariadne_mvp, close Issue #26; only then create feature/ariadne_mvp_e11_v2 from the exact release commit, verify ref identity, and conduct separate ENH-E11 execution preparation exclusively on that branch with a **new** Run ID and separate work root; inspect reusable old requirements/basic design only as historical input. Review upper contracts, actual G01 semantics, independent 07/Oracle and protected closure anew; decide A/B per component. Establish new 05 grants and Trial, then perform normal coding/assembly/test. Candidate does not exist before new implementation. Any long run needs its own independent preregistration, actual pilot budget and science grant. Archived G01 identity, prior PASS/FAIL/BLOCKED, T3 partial evidence and acceptance conditions remain historical. No new G01 trial authorized by this handoff.

## Output

Record reviewer identity/role separation, examined commit, test commands/actual results, issue AC matrix, findings and release recommendation in this Issue #26 work root. Author-side fixes must be reviewed again for affected scope. Stop at unresolved Owner decision (upper contracts/scientific policy) or genuine environment/independence blocker; do not request redundant authorization for administration or scoped repair.

## Owner-approved branch boundary (2026-12-08 JST)

Owner accepted completing Issue #26 before branching for ENH-E11 replanning. Keep common workflow/template changes on `prototype/ariadne_mvp`. Preserve `archive/ariadne_mvp_e11` at b19f685d8f464a06dadbc2afd976c108b491bc38. Owner-confirmed new branch name: `feature/ariadne_mvp_e11_v2` (name fixed on 2026-12-08 JST; branch not yet created). This is a branch/sequencing decision, not a waiver of independent review or authorization of G01 execution.

Execution order: (1) finish S06 current-version regression, independent Reviewer and authenticated checkout evidence; (2) resolve mandatory findings, establish accepted workflow release and record exact full release SHA on prototype; (3) Close Issue #26 after acceptance and release/handoff readiness; (4) create the new feature branch from that exact release SHA (never from archive or a moving unverified HEAD); verify the new ref; (5) on feature only, establish distinct Run ID/work root and re-evaluate reuse of historical requirements/basic design; re-author ENH-E11-specific contracts and independent verification conditions as needed before new G01 approval. Subsequent common-template defects are handled on prototype and incorporated after impact review; no silent instance migration. Do not create the new branch or write new G01 contracts while Issue #26 remains NOT_RELEASED. Existing archive grants and candidate evidence remain historical.

## Reviewer execution entry (approved name confirmed 2026-12-08 JST)

The Reviewer must be a separate session from the implementation author, with access to an authenticated Git checkout in the existing development environment. This chat has no mechanism to launch that session or execute on that environment. A new reviewer session is not a new enhancement or G01 trial.

Use a clean disposable clone of the repository at branch `prototype/ariadne_mvp` (do not overwrite an existing worktree or push synthetic data). Check the exact remote HEAD before review; compare with implementation baseline 58a627ae34dbce83133b34a3a412fb52752532f9. Confirm later commits are records only. The branch name for the eventual post-release ENH-E11 work is fixed as `feature/ariadne_mvp_e11_v2`.

From the clean clone's root, with its authenticated origin (if another configured remote is used, explicitly verify it and substitute its name), run the real unmodified checkout function:

```bash
git status --porcelain --untracked-files=all
git rev-parse HEAD
git ls-remote --exit-code origin refs/heads/prototype/ariadne_mvp
PYTHONDONTWRITEBYTECODE=1 python - <<'PY'
import sys
from pathlib import Path
root = Path.cwd()
sys.path.insert(0, str(root / 'docs/wiki/develop_memo/_work/agentic_enhancement_workflow_template/40_operator_workflows/tools'))
from validate_agent_execution_readiness import checkout
print('CHECKOUT_VERIFIED', checkout(root, 'prototype/ariadne_mvp', 'origin', 'kousuke-ota-datascience/causal-atelier'))
PY
```

Then execute current template tests from the tools directory (not a copied or old instance):

```bash
cd docs/wiki/develop_memo/_work/agentic_enhancement_workflow_template/40_operator_workflows/tools
PYTHONDONTWRITEBYTECODE=1 python -m unittest -v test_gate_authority test_workflow_evidence test_workflow_metadata test_prompt_materialization
PYTHONDONTWRITEBYTECODE=1 python -m unittest -v test_readiness_integration test_issue26_s06
PYTHONDONTWRITEBYTECODE=1 python -m unittest -v test_runner_lifecycle
PYTHONDONTWRITEBYTECODE=1 python -m unittest -v test_published_template_integration
```

Record actual commands, exit statuses, observed case counts and cleanup. Split bounded invocations when needed; 90/90 is the previously recorded developer-side result, not a presumed independent result. The actual checkout function verifies target Git transport/identity; the test modules exercise synthetic role grants and candidates in temporary repositories. Neither substitutes for the semantic review in Required independent actions. Verify all 32 Issue acceptance criteria, explicitly distinguishing method-specific obligations deferred to actual ENH-E11 execution from unmet Workflow requirements. Do not edit implementation while acting as independent Reviewer. Record the independent review report in this work root (or return it to the operator for publication if write access is unavailable). Do not close Issue #26, create the new feature branch, or authorize new G01 in this reviewer role. Report exact reviewed SHA and release recommendation to the operator.

Execution status as of this handoff: independent reviewer session NOT_STARTED; authenticated target checkout NOT_VERIFIED. Local git ls-remote in the chat environment failed with exit 128 / Could not resolve host: github.com. No independent verdict is inferred from the developer evidence.

## Superseding continuation scope (Owner approved 2026-12-08 JST)

The full independent review has already been performed (independent_reviewer_report.md). For continuation, use [scoped_closure.md](scoped_closure.md) **instead of repeating the full review above**. Recheck only the changed standard instance copy/materializer flow, Python Oracle launch and scoped escalation-report requirement; confirm the recorded R2-R5 disposition. No new G01 calculation, ACL audit, human-triage proof, or all-suite rerun. Preserve historical review. Report focused independent result and examined SHA; Operator completes release and branch after accepted result.

## Closed review continuation (2026-12-08 JST)

No additional independent Agent invocation required for the limited corrections, following Owner's suggestion to perform local self-check and the approved scoped closure. See [release_handoff.md](release_handoff.md) for actual focused observations, residual boundaries and release disposition. Do not execute the earlier pending reviewer instructions. Original independent FAIL remains historical.
