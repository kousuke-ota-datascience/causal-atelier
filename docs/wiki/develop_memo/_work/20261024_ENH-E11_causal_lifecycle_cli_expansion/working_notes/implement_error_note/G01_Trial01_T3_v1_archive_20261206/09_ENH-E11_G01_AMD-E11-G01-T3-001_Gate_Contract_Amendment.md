# AMD-E11-G01-T3-001 — G01 T3 quantitative acceptance revision (Owner option C)

Date: 2026-12-06 JST
State: OWNER_POLICY_C_ADOPTED / FORMAL_09_REVIEW_AND_ACCEPTANCE_FREEZE_PENDING / T3_V2_NOT_AUTHORIZED / G01_999_BLOCKED
Scope: G01/Trial01 only; not a general revision of G02–G10.
Owner decision in chat: 「C案を採用して」
Fixed Trial Candidate: `ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96` (unchanged).
Historical authorities: [DEC07](../../working_notes/20261116_sr04_dec07_quant_mc_compute_budget_owner_decision_proposal.md), [Owner 274](../../00_enhance_background/Revised_requirements_definition_documents/combined_review/274_20261129_g01_t3_preregistration_owner_policy.md), [Gate 07](07_Ariadne_ENH-E11_G01_test_instruction.md), [T3-v1 preregistration](../../30_test_report/G01/Trial01/t3_review/independent_s09_b05_t3_preregistration.md), [T3-v1 execution grant](../../30_test_report/G01/Trial01/t3_review/owner_t3_execution_authorization_20261130.md). This record captures the adopted policy and proposed formal 09 delta; it is not a new executable registration, freeze, execution authorization, or independent verdict.

## 1. Owner-adopted C policy

| Requirement | T3-v1 | C / proposed T3-v2 |
|---|---:|---:|
| Mandatory DGP/CI cells | 9 | 9 (same O/L/M × fisherz/chisq/gsq) |
| Sample size | 2048 | 2048 |
| Replicates per cell | 6000 | 500 |
| Total attempts | 54000 | 4500 |
| EP true probability lower bound | .80 | .80 |
| F true probability upper bound | .10 | .15 |
| R and A | Hard | report-only (all definitions, denominators and values retained; same-threshold EP implies R and A) |
| Hard comparisons | 33 | 18 |
| statistical acceptance | one-sided Bonferroni .05/33 | IUT, each one-sided alpha=.05, all 18 must PASS |
| design MCSE | <=.005 | <=.015 at design assumptions |
| family pass probability design lower bound | >=.90 | >=.90 |

EP = exact valid named PAG, F = at least one false adjacency OR technical failure. F relaxation is a genuine performance requirement reduction, not equivalent to v1. The Gate-wide IUT controls false acceptance of the conjunction at .05 (if any null is true, passing the Gate requires rejection of that true null), without assuming independence. This does not provide v1 simultaneous per-comparison error control or simultaneous confidence intervals. Keep individual results descriptive, not standalone familywise-certified claims. Do not generalize IUT to gates where any one comparison passing suffices.

Retain the existing nine DGP/CI cells, true MAG/PAG, sample size, alpha=.05 for underlying CI tests (distinct from acceptance alpha), depth/max_path_length=-1, BK=null, bootstrap=0, fixed backend, all exact contracts, all failure counts, diagnostic metrics, data-pairing policy, independent review, and scope limitations. Technical failure, timeout or ineligibility maps EP/R/A=0, F=1. No denominator exclusions or retries. Invalid graph, false scientific success, other exact contract violation independently prevents PASS. R/A remain reported for applicable cells; A N/A for M. No new production change, candidate regeneration, Coding Authorization, or automatic release of downstream gates. Bridge stays UNFULFILLED/DEFERRED_TO_G10_P05; BK-positive and genuine scientific negative production remain deferred; legacy TD remains OPEN.

## 2. Recalculated acceptance boundaries (Author, not independent Reviewer)

R=500, one-sided z=Phi^-1(.95)=1.6448536269514722. PASS requires Wilson bound in the required direction AND exact one-sided binomial tail <=.05 against the threshold. FAIL uses the opposite Wilson bound strictly beyond threshold, as in v1; otherwise INCONCLUSIVE. All 18 comparisons plus exact contracts must PASS; incomplete is BLOCKED. No rounding before decision.

| Metric | PASS | INCONCLUSIVE | FAIL |
|---|---:|---:|---:|
| EP count | >=416 | 386–415 | <=385 |
| F count | <=61 | 62–88 | >=89 |

Design assumptions retained EP=.90, F=.08 (not observed outcomes or guarantees). MCSE=sqrt(p(1-p)/500): EP=.013416407864998736, F=.01213260071048248. At design assumptions, exact binomial PASS probabilities: EP P(Bin(500,.90)>=416)=.9999989823442619; F P(Bin(500,.08)<=61)=.9995613460785651. Union bound for nine of each: 1−9(1−power_EP)−9(1−power_F)=.9960429558054424, no comparison independence assumed. This satisfies the design targets. MCSE is at design assumptions, not a universal bound for any true p. Computed with SciPy binomial cdf/sf and Wilson formula in chat-side Python; independently reproduce in the pinned environment before freeze. No candidate or formal experiment was run here.

Existing v1 preflight mean CPU 2.57682 s and wall 2.60733 s per cold attempt give approximately 3.22 core-hours and 3.26 wall-hours for 4500 attempts; not a new measurement or a budget authorization. Retain cold production path for this decision; resource caps must be separately preregistered and approved (no automatic carryover or unapproved new cap). Keep aggregate resource enforcement, single worker, timeout, and failure accounting unless separately approved.

## 3. Historical evidence and campaign transition — blocking prerequisite

The status of the local T3-v1 process, completed replicate count, and whether any formal outcomes have been seen are UNKNOWN in this chat. Do not infer unrun status from repository reports. Before v2 activation, record actual v1 process state, campaign identity, ledger integrity, attempted count and exposure history without inspecting scientific outcomes merely to select a favorable design. Preserve v1 registration, execution grant, source hashes, ledger, and any completed results/independent verdict as historical evidence under their original conditions. Do not overwrite, truncate, cherry-pick, retroactively relabel or treat the first 500 v1 trials as an automatically valid v2 campaign. If v1 is still running, stop/preserve it safely before launching any replacement; this record neither performs nor certifies local process control. Do not restart v1 or launch v2 on the basis of this record alone.

Default proposal: independent fresh T3-v2 campaign and nonoverlapping root/stream IDs, fixed before new formal draws; no Pilot, preflight or v1 outcomes in v2 denominator. Independent Reviewer must assess whether design change was outcome-dependent, and any implications for error control across campaigns. If v1 evidence was seen or alternative campaign acceptance would inflate overall false acceptance, resolve inferential scope and required control explicitly before freeze; do not claim .05 across the combined history by IUT alone. V1 results, if complete, remain reportable under v1. V2 is a new prospective standard, not a revision of historical results.

## 4. Required continuation

1. Confirm actual v1 execution/exposure disposition; preserve evidence and record the transition. No performance peeking, optional stopping, favorable selection or combining campaigns.
2. Author prepare bounded Gate07 and DEC07 G01-only exception, Owner 274 supersession by this record, relevant trace/authority references; preserve original historical docs and downstream gate policies. Formalize this 09 under existing governance and freeze revised acceptance separately from implementation. Do not modify production/source/test/schema/lock or existing checkpoints. Review whether any additional normative references require minimal updates.
3. Independent Reviewer validate exact cutoffs and scoring, IUT claim/scope, 500-rep design/assumptions, evidence reuse for same candidate, and v1 disposition. Preserve existing S09/B05 PASS for unchanged claims; independently review changed acceptance scope, not blanket re-run.
4. Create separate v2 registration and evidence-side runner/auditor (do not overwrite v1), fixed fresh RNG, hashes, expected count, resource controls and nonformal preflight. Check full ledger completeness, failure accounting, threshold boundaries, candidate/environment identity. Determine proposed budget based on existing measurements plus appropriate reserve. Obtain separate execution grant for exact registration identity before any v2 formal generation.
5. Complete all 4500 registered attempts, independent evaluation of all 18 Hard comparisons plus exact contracts, and 010/999 reassessment. Until then G01 remains BLOCKED / PROMOTION_NOT_ALLOWED.

The Owner's C choice approves policy, not the detailed formal 09 freeze, resource cap, local stop confirmation or T3-v2 execution. No independent scientific verdict or formal execution is claimed in this record.
