# S06 — Published-template execution and historical decision routing

Baseline: 031b4e8059f02dd592710d4adc30d05fbd02fb66. Developer-side validation; NOT_RELEASED, not independent acceptance.

## Exact source and environment

Local Python 3.13.5 / Git 2.47.3. The 23 relevant source files at the pinned baseline (5 runtime modules, 9 actual prompt/support documents, 5 contract/schema templates including 05 example, 4 report templates) were retrieved through the authenticated GitHub connector, reconstructed locally and each verified by exact Git blob SHA. Local GitHub clone / ls-remote failed with DNS error (exit 128). The local integration test uses a disposable checkout and **actual local bare repository**; only the CLI ls-remote transport is redirected to that bare remote, never fabricated ref values. Other Git operations and repository identity URL checks are actual Git commands. No real ENH-E11 G01 instance, Owner grant, product changes or external push. Narrative template fields are explicitly synthetic FIXTURE_ONLY, not real contract authorship. Actual template source, not a stand-in prompt, used for materialization.

CLI materializer run separately with default and enabled repair: 8/9 prompt/support documents respectively, all 5 runtime tool copies byte-identical; both PASS. The baseline new integration file exercised five scenarios, 5/5 PASS (7.827 s).

## Reproduced defects and fix

Three negative cases failed against the baseline (3/3 expected rejection tests FAIL, 4.211 s): historical unauthorized FAIL routed to 08; historical unauthorized BLOCKED routed to 31; FAIL with actual tested SHA different from candidate routed to 08. All returned exit 0 when exit 2 was required. Existing historical-PASS audit did not cover these continuation routes.

The fix factors a common historical decision audit for PASS/FAIL/BLOCKED; recorded historical active Trial, actual test-start authority commit, test grant, fixed candidate, protected contract and verification commit are checked. Test grant must contain the 999 write path. FAIL requires exact tested Candidate, as does PASS. BLOCKED may report NONE if no execution occurred, or actual observed commit on failed identity audit. Existing valid authorizations remain valid; the check does not require new Owner decisions. Direct consolidated 08 requires valid historical FAIL and unchanged 07 at both remediation entry and new Candidate testing. Historical authority still presupposes actual authenticated Operator/Reviewer provenance; a Git record does not establish this alone.

## New executable integration tests

Command from common template 40_operator_workflows/tools:
`PYTHONDONTWRITEBYTECODE=1 python -m unittest -v test_published_template_integration`

| Case | Final result |
|---|---|
| Actual prompt generation, enabled/disabled repair, exact copied tools, refusal to overwrite different Run | PASS |
| P01/P02 -> Assembly -> detached Candidate oracle PASS -> downstream single readiness | PASS |
| Actual local bare remote ref mismatch and out-of-scope commit rejected | PASS |
| Oracle FAIL -> downstream blocked -> actual 08 -> Trial02 new candidate -> oracle PASS -> downstream eligible | PASS |
| BLOCKED with NONE tested SHA -> test-side external repair -> same Candidate test resume | PASS |
| Historical unauthorized FAIL rejected | PASS |
| Historical unauthorized BLOCKED cannot resume test/repair after later grant activation | PASS |
| Historical FAIL with wrong actual tested SHA rejected | PASS |
| Test grant without canonical 999 write scope rejected | PASS |

Final run 9/9 PASS, 17.020 s. Actual oracle subprocess uses separate detached worktree and fixed toy assertions; verdicts/approvals are synthetic, not scientific acceptance. Modified source SHA-256 9e2f90650fbd3f706b837657fb1cb5a21cd35e09cbf4f311f5d328a9f88254c8 (blob b3da94abe012ac48100b2d34ae108a0db28fa2ab); test SHA-256 a6d4ce303b6a0c4f7e526cd71c035122b8ae93ea022ecfd2ca5f33a3d89339d5 (blob 26a29af8139b8b65011a5f4d16bbd8a2b76633a3). Test uses baseline exact document templates; matching documentation clarifications in the implementation commit do not rename metadata or placeholders. Previous 81-case evidence pertains to previous candidate; a new full-suite regression on the modified code and independent review remain pending. No formal release, no G01 run.

## Remaining boundary

Actual authenticated target Git checkout/remote verification remains unperformed (DNS unavailable); actual local Git transport evidence is not proof of authenticated target transport. Independent reviewer/actual Agent behavior remains required. Science-mode prior synthetic tests not re-executed in this new suite. The additional test file is test-only, never copied as a runtime module.

## Post-commit reproduction

After implementation commit 58a627ae34dbce83133b34a3a412fb52752532f9, locally applied its three changed executable-input document clarifications (08, 999 template, test entry prompt); SHA-256 for all three matched the committed manifest. Ran the exact new test suite against these current files: **9/9 PASS, 0 failures/errors/skips, 19.226 s**. This supersedes the earlier 17.020 s run for the affected actual-template integration tests, not for the earlier 81-case suite. No actual authenticated GitHub transport or independent Reviewer. Archive ref b19f685d8f464a06dadbc2afd976c108b491bc38 unchanged.
