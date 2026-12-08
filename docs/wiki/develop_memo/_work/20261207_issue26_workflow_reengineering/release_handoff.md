# Issue #26 release and ENH-E11 restart handoff

## Release disposition

Workflow version `issue26-v1`, 2026-12-08 JST. Accepted for new Enhancement planning/instantiation under Owner-approved scoped closure. Original independent verdict FAIL (24 PASS / 2 FAIL / 6 BLOCKED) remains unaltered at b68c8e9e44650b8a953f13ef503ae2b09d7e7034. The original review used authenticated checkout, verified archive and 90 existing + 5 reviewer cases (after correcting PATH). This disposition is based on that evidence, revised acceptance scope approved by Owner, correction commit 64a4c3e8d91efe0f0e73337c4167ed60df425825, and focused self-check in the present chat at Owner's suggestion; it is not a replacement independent PASS. No separate Agent invocation for mechanical correction verification. Exact release SHA is the commit introducing this record and updating the template release headers; identify it by Git and record it in Issue #26. No extra release tag required.

## Focused self-check (executed)

Python 3.13.5 / Git 2.47.3. Actual current Appendix Python copy snippet, Oracle method, active and archive path lists matched Git-derived SHA-256. Local disposable fixtures; no authenticated GitHub checkout in this chat. The prior independent authenticated check remains applicable to unchanged runtime code.

| Check | Observed |
|---|---|
| Git tree active vs manifest | 84/84, no missing/extra paths; 14 historical paths |
| Exact selective-copy snippet, real path lists with distinct fixture bytes | exit 0; destination exactly 84 paths, byte equality; 14 historical paths and source manifest absent |
| Existing destination | nonzero exit, marker preserved; source unchanged |
| Original Oracle method under PATH with git only (no python/python3) | FileNotFoundError reproduced |
| Fixed Oracle method, correct/incorrect detached Candidate | exit 0 / 1 respectively; both temporary worktrees removed |
| Changed 5 active files in correction manifest | all SHA-256 match |
| Runtime modules and Entry Prompts vs independent reviewed SHA | unchanged |
| Escalation | prior independent probe upper-contract edit rejected post-scope and preflight (both exit 2); 06/Pxx prescribe facts/options/rationale/impact, prompts prescribe stop/report; synthetic report below |

Copy snippet digest 76a2c815ce9006c8e7f1d068e105852162eabc1afe374537bbd98b5733143992; Oracle method 6ebf5917cb3d9693982d1edc60fb891fea2f77693ad16b4384b61e394d45cbfb; active path list 1a548e7af3b4f22e6b28ee24845a9009f2af44ce64866c7979733c354590570f; archive path list 3bdd14dd968b42427753b28a4bbf417609a3ad01d5fb95142e5e6bc8045d574f. These are local focused execution and source identity checks, not a complete new integration suite or independent review. The unchanged materializer's 31 default/opt-in and tool-copy behavior was independently verified previously; not re-run. No new product or scientific tests.

### Synthetic escalation example (author-side document check, not a new Agent behavior test)

Use the actual independent probe test_upper_contract_stops_existing_grant as input. Facts: fixture upper/req.md changes P01 public meaning; post-scope and new entry exit 2 (outside permitted scope; protected content changed). Stop affected package and do not push unauthorized modification. Decision: A) restore approved upper contract and implement only delegated internal changes, recheck affected scope; B) if new public meaning is genuinely required, request Owner decision via 09 and impact review of 06/07 and dependent guarantees, then reauthorize affected scope. Reason: current grant protects public meaning; change cannot be silently accepted. Impact: P01 and affected downstream P02/assembly/acceptance evidence must be reviewed if B adopted; do not assert actual product impact from fixture. Owner receipt or response not required to validate reporting content. No actual Owner decision or new grant requested by this example.

## Final AC disposition (revised Issue scope)

Original 24 independent PASS criteria retained. AC08: stop evidence + report check above; AC09: independent observed write rejection and trusted-role/authority scope, no read ACL requirement; AC25: independent 7/7 lifecycle + separate service result, deployment-specific proof deferred to actual run; AC27: non-adoption with rationale and explicit re-entry condition, no Warm/batch/persistent/parallel substitution approved; AC28/29: corrected selective copy and focused execution/source checks; AC31/32: this release version and restart handoff. Acceptance of 32 criteria is an operator closing disposition under the revised scope, not a retroactive change to independent verdict.

## ENH-E11 restart handoff

After Issue #26 closes, create `feature/ariadne_mvp_e11_v2` from the exact release commit on `prototype/ariadne_mvp`. Use this feature branch only for ENH-E11-specific planning and implementation. Preserve `archive/ariadne_mvp_e11` at b19f685d8f464a06dadbc2afd976c108b491bc38. Historical G01 Candidate ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96 remains historical; old G01 BLOCKED_INCOMPLETE / PROMOTION_NOT_ALLOWED, no historical partial T3 or unissued T3-v2 grant reused.

1. Read current common template README and Appendix on release baseline; select a new unique Run ID and a distinct work root. Use the active manifest copy and materialize instance-specific prompts/tools. Do not overwrite the old instance.
2. Re-evaluate old requirements and basic design as historical design inputs. Retain valid substance; revise incompatible contracts, not blanket rewrite. Re-evaluate Gate/Package decomposition and delegated detailed design A/B per component. New upper contracts and G01 06/07/required Pxx must be self-contained.
3. Establish new independent acceptance/Oracle and protected closure, review consistency, then obtain actual Owner decisions and generate new 05 grants, active Trial. Candidate exists only after new implementation and completion; no reuse of historical acceptance or authorization. Use new instance readiness and normal role routing.
4. For formal long scientific execution: establish exact Candidate and approved scientific preregistration, independent Runner, environment/pilot budget, resource/stop/failure accounting and authorized science execution. Cold/Warm equivalence and route adoption conditional on method-specific evidence; no automatic change of scientific thresholds/attempt counts or adoption of Warm, batch, persistent, parallel. Independent 999 remains required for new Gate acceptance.
5. Common workflow defects discovered during new run are fixed on prototype with impact-based incorporation to feature. Do not silently change the released instance.

This handoff authorizes replanning only under the already approved sequencing decision, not a new G01 coding or science grant. Routine closing consists of recording release SHA, closing Issue #26, and creating/verifying the named branch. No further Owner approval for those actions. Do not start new G01 in this closure.
