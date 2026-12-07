# S06 — Verification and adversarial review (in progress)

State: DEVELOPER_VERIFIED_PARTIAL / NOT_RELEASED. This report is not independent acceptance and does not authorize ENH-E11 execution. Starting integrated candidate 40f043969b6f8012c363a7135de364229c635575. Actual local Python 3.13.5, Git 2.47.3. Baseline integrated source matched repository blobs; baseline command python -m unittest -q ran 38 tests, all PASS (6.106 s).

## 1. Findings and implemented corrections

| Finding | Impact / observation | Fix | Verification |
|---|---|---|---|
| S06-F01 | Registered science input was not necessarily excluded from grant output; directory/empty registration accepted mechanically | Require nonempty regular file, protect current Trial registration from role write scope | registration/output conflict and narrowed scope cases |
| S06-F02 | Fetch URL checked, push URL and multiplicity unchecked | Require exactly one fetch and one push URL, both matching declared repository | Real Git remote config mismatch and multiple push URLs |
| S06-F03 | PACKAGE_COMPLETE resolved from status alone, missing/mismatched mandatory checkpoint detail report not detected | Exact canonical checkpoint report + Run/Gate/Trial/Package, state and checkpoint SHA equality | Missing and conflicting detail report |
| S06-F04 | Empty duplicate header or case-variant duplicate could be ignored | Reject empty/unresolved and casefold-duplicate header declarations | Blank and case-conflicting header |
| S06-F05 | Selected Owner approval source could overlap grant write scope | Add decision paths of selected approvals to prohibited roots | Broad owner write grant rejected |

Fix commit 7c9d45f8d711f5e094020b2e15db88961a14c1d8. Six exact locally tested file SHA-256 values recorded in manifest. Additional actual Git mode change/deletion/symlink rejection, A/B synthetic delegated design creation/revision and upper-contract change rejection tested. A/B uses a toy function and actual Git diff; it does not evaluate a separate Coding Agent's scientific design ability. No new Owner decision, no product changes.

## 2. Runner lifecycle fixture

The new test_runner_lifecycle.py is a POSIX **test-only fixture**, not a generic production science runner. It uses a fixed synthetic registration, exclusive file lock, per-attempt durable file records, actual subprocess exit/wait, independent process session, and deterministic missing-ID resume. No formal G01 simulation or real DGP/threshold was run.

| Test | Observed outcome |
|---|---|
| Normal | exit 0, COMPLETED, all three IDs |
| Child failure | exit 7, FAILED, only completed ID 0 retained |
| Controller exit | detached worker continues; duplicate launch while active exit 73; completion after pause removed |
| SIGTERM | exit 75, INTERRUPTED; resume only missing IDs, existing ID record mtime unchanged |
| SIGKILL at paused boundary | exit -9, stale RUNNING not success, only ID 0; resume missing IDs |
| Registration or ledger mismatch | exit 74, no further attempts |

Test source SHA-256 77e99399f5c5a86ae82e92a492ac422cff232ed6c79b2ac054e4b928a99b3127, Git blob dc9a66cd2487819a96407dc0e035950dd0165c51. The test is not copied to runtime instances. Limitations: process separation and restart tested on this POSIX environment; no actual VM/session service, host reboot, storage power-loss, abrupt kill during a live child, resource-budget enforcement or formal science runner was tested. Fixture stop/failure injections are synthetic; actual runner must satisfy 07 and the approved registration, including incomplete/failure denominator and child cleanup. No claim that Warm is equivalent to Cold or that batch/persistent/parallel should be enabled.

## 3. Reproduction and results

At common template /40_operator_workflows/tools, run python -m unittest -q. Local exact code under /tmp/wf26:
- Integrated baseline: 38/38 PASS.
- Additional adversarial tests: 10/10 PASS (1.878 s).
- Runner fixture: 6/6 PASS (20.171 s).
- First combined invocation reached tool wall-time limit after completing the six lifecycle tests; not a complete suite result.
- Fresh full combined run: **54 tests, 54 PASS, 0 failures, 0 errors, 0 skips (29.382 s)**.

Existing CLI fixture mocks GitHub network response; new remote URL mismatch tests use actual local Git config and reject before contacting GitHub. Actual Git content/commit/ancestry tests are not mocked. Current branch state read using authenticated connector, not a real local clone of private repository.

## 4. Remaining verification

Actual-template prompt materialization and contract/report cross-document audit, regression disposition contrast cases, complete Issue #26 AC-to-evidence matrix, and genuinely separate reviewer review remain. The direct formal FAIL route is CONSOLIDATED + SINGLE_EXECUTION; DELTA/Rxx must be explicitly designed before use. Protected closure, independent oracle and Owner provenance are reviewed/operator trust boundaries, not proven by Git syntax. Formal method runner feasibility, resource budget and any Cold/Warm replacement belong to the new G01 planning and authorization; none approved here. Maintain NOT_RELEASED until mandatory workflow acceptance requirements are satisfied.


## 5. Scoped recovery and regression contrast extension

Added 3 passing tests (13/13 in test_issue26_s06, 6.811 s). The local recovery case invalidates P01/P02 checkpoints before candidate fixation, records PACKAGE_BLOCKED as Operator evidence, repairs P01 using original D grant, re-verifies P02 without source delta and returns to valid assembly with the same D approval. A new Owner approval is not needed for the mere status update. Protected contract changes still stop execution. Test fixture does not substitute for actual focused package verification.

Actual subprocess assertions: baseline legacy/critical exits [1,0], candidate [1,1]. Legacy failure reproduced, critical assertion is a new regression and would block a mandatory guarantee; same first failure is insufficient. Missing deliberately absent dependency raises ModuleNotFoundError (environment blocked). NOT_VERIFIED / OUT_OF_SCOPE do not acquire a fake exit code or PASS; the appropriate disposition requires reviewed scope/evidence. No generic classifier added. All decision paths in the current Gate record (not only grant-selected decisions) are now protected against overlap; test confirms nonselected decision source is not writable. Modified tested source SHA-256 a6c5591f61749152cab5b11e2cc10876a4053c95deef55c3c20c3083ffd6f466, test SHA-256 22d9bfa23800b85d7c1acc2a429c9ebfcd02f6ec82795c609a478ffeb9c383d0. Full combined suite after these additional changes still to be rerun. Release remains blocked.

## 6. Further document review and test harness defect

Reviewed upper snapshot guide, 05 traceability review, 09 amendment and 80 history; clarified editable DD vs upper snapshot, mandatory compatibility/science/closure review, selective authority/evidence re-baseline and explicit trust boundary. Other reviewed docs include 02, 06/Pxx/07, template structure, preflight templates and browser policy; not an exhaustive independent document review.

The 54-test combined pass in section 3 is historical, not a pass claim for later changes. Subsequent combined invocation including metadata tests reached the tool execution time limit; investigation observed one orphaned **fixture-only** worker paused after its parent test process was interrupted (PID 29565, temporary fixture directory /tmp/tmpfv523lfv). It was terminated, and a later process check found no remaining fixture worker. This demonstrates that detached execution must include its own bounded wait/stop mechanism. Fixed test-only worker pause deadline, child wait timeout/reap and separated worker stdout/stderr. Added actual watchdog case (exit 76, FAILED, partial ledger). Revised runner file SHA-256 a8a5c66f20be9d019a0661f73005a936ce7559020d5c912791816803c0a2dc69, Git blob 4ea69ee9d003608813f0e621cd17a56bbe91b2f0. Revised runner suite produced six individual OK results including watchdog, then tool timeout at final SIGTERM/resume test. Separately reran that exact test: 1/1 PASS (4.409 s). Thus all seven revised cases have individual passing observations, **not a single completed combined run**. Existing metadata suite 23/23 PASS with file exactly matching repository blob 67f8fed5b4d08ef725224262e77a1cdf04bf72e9. Initial manually transcribed local copy omitted one fixture gate ID and failed; corrected transcription verified against the original blob, no metadata source/test change in repository. Full final-version aggregate test remains pending. No actual E11 process launched.

## 7. Current test and static document audit

Non-Runner command: python -m unittest -q test_gate_authority test_workflow_evidence test_readiness_integration test_prompt_materialization test_issue26_s06 test_workflow_metadata. Result: 74 tests / 74 PASS / 0 failures / 0 errors / 0 skips, 14.198s. Revised Runner seven distinct individual passing observations as in §6. Combined latest single-process test is not claimed. Total 81 distinct current cases observed passing in separate invocations. The 54-case combined earlier result remains historical. Local fixture process inspection before final isolated SIGTERM test found none running.

Actual GitHub-source static check of all seven role prompts at 03fdd483aa1dc46600428381671570171a73caea: substitute all ten fixed variables; verify each assignment exactly once; only Gate/Trial (plus Package for package role) remain; each mode correct, science mode present in test, write roles include --check-from. 7/7 pass. Actual canonical status, checkpoint, completion, 999 template header requirements: 4/4 pass. This is static checking of exact published source, not running Python materialization on the complete published template; materialization tests use synthetic prompt fixtures. Tree inventory: 83 active manifest files, no missing/duplicate; 14 unlisted historical _bkup files excluded explicitly. Archive ref b19f685d8f464a06dadbc2afd976c108b491bc38 unchanged. Remaining independent review and actual target-environment instance/remote verification specified in independent_reviewer_handoff.md. No real grant or new G01 execution. NOT_RELEASED.

## 8. Published-template execution and continuation defect correction

See [S06 published-template execution](s06_published_template_verification.md) for exact source, local real-bare-remote integration, 3 reproduced negative defects and the 9/9 fixed-version test result. Historical 81-case pass is not a current aggregate result. Independent acceptance and actual authenticated remote remain pending.
