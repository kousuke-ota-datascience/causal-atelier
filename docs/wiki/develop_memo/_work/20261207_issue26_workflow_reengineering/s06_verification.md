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

## 9. Complete developer-side regression of the current candidate (2026-12-08 JST)

Verified against HEAD 8907732ff5f30720a06448d9d4114744d7f977a2 (implementation 58a627ae34dbce83133b34a3a412fb52752532f9). All 31 local executable input files (5 runtime modules, 8 test modules, 9 prompt/support docs, 5 contract/schema templates, 4 report templates) match current manifest SHA-256. Python 3.13.5, Git 2.47.3, local disposable Git repositories. Commands used PYTHONDONTWRITEBYTECODE=1 python -m unittest with explicit modules/cases.

| Test modules | Result | Time (s) |
|---|---|---:|
| test_gate_authority, test_workflow_evidence, test_workflow_metadata, test_prompt_materialization | 43/43 PASS | 0.913 |
| test_readiness_integration | 18/18 PASS | 5.632 |
| test_issue26_s06 | 13/13 PASS | 6.579 |
| test_runner_lifecycle | 7/7 observed PASS, split | see below |
| test_published_template_integration | 9/9 PASS | 16.735 |

Runner suite invocation reached tool timeout after five OK results (abrupt exit, child failure, controller exit, normal completion, watchdog); registration/ledger mismatch and SIGTERM resume were re-run together: 2/2 PASS, 7.904 s. Process inspection after those tests found no remaining fixture worker. All eight current test modules represented; **90 distinct test cases passed in bounded separate invocations**, no failed assertions in completed runs, no claim of one uninterrupted full run. Local reconstruction of test_issue26_s06 initially differed by one blank line; corrected and reran with exact manifest hash. The suite still uses synthetic approvals and local fixture transport. Not an independent review or actual authenticated target GitHub checkout. The prior 81-case regression gap is closed. No product or G01 execution.

### Exact tested source inventory (SHA-256 / template-relative path)

```text
97f3250cad49162d3e5a9bd2dccf070468cfe09a609779f51b0a7dae7b5963c6  10_enhance_instruction/{{GATE_ID}}/05_gate_authority.example.json
5f7dac74aa782c4c77b47664a55a791eaaba9071abb9d178ac03bbd8323354c6  10_enhance_instruction/{{GATE_ID}}/06_{{GATE_ID}}_{{PACKAGE_ID}}_{{PACKAGE_SLUG}}.md
0fcb54f93b057366b0f2c512c63593ad0035a27a4532f5af7966947e3eec6878  10_enhance_instruction/{{GATE_ID}}/06_{{PROJECT_NAME}}_{{ENHANCE_ID}}_{{GATE_ID}}_implementation_instruction.md
89a270ca7fe09539631ea0860e0a332cd60be9186014db9b9a3346e942cf1d3c  10_enhance_instruction/{{GATE_ID}}/07_{{PROJECT_NAME}}_{{ENHANCE_ID}}_{{GATE_ID}}_test_instruction.md
135e8878ba8563f51b562bf69b008647738cd60bc76f0922c2260b32fe2515dc  10_enhance_instruction/{{GATE_ID}}/08_{{ENHANCE_ID}}_{{GATE_ID}}_{{TRIAL_NO}}_Remediation_Instruction.md
f5eac311118aec13aaf5287a5533aa5191a1339a3ce2cf8f1bbd23c01850c662  20_implementation_reports/TEMPLATE_implementation_checkpoint_report.md
c68ed4c8e0aa2e1a97b7667478eefb851c20c5430ce163c082ac31106aeb7feb  20_implementation_reports/TEMPLATE_implementation_completion_report.md
aa87a2ce2a754c4a07a86d16245d1d08151bacf1fbb40c46a5a29d4e8cffce5b  20_implementation_reports/TEMPLATE_package_execution_status_report.md
6cf20cd4f0c9e24eb6a0c27dc7ed096afa617cf608c08dda335e66e0253ebd49  30_test_report/TEMPLATE_gate_decision_report.md
08866cbbee09ad17bd5315d7e70afe8b83d18ebec6775133aad60fb12d655455  40_operator_workflows/agent_entry_prompts/00_variable_conventions.md
7e865d8c9366193c6f5dd52f092db8eca665016482d2c3f4c480c5900a6c0f47  40_operator_workflows/agent_entry_prompts/10_normal_execution_01_single_execution_coding_agent_prompt.md
6859e3a08a1c5bc1b08924bce2da1dd309ca2434561005768ba04e19052d2d25  40_operator_workflows/agent_entry_prompts/10_normal_execution_02_work_package_coding_agent_prompt.md
f59818a8be1f60e5a3caae439ec2ea0d62de596b79e0e106e4cf0b04569f0dab  40_operator_workflows/agent_entry_prompts/20_candidate_assembly_01_work_package_candidate_assembly_agent_prompt.md
39e396d9e110a3de3940f00106b77690b3af1bcb2f232aa54d75563b4a2d19a6  40_operator_workflows/agent_entry_prompts/30_independent_verification_01_test_agent_prompt.md
c030373b3a61a2e915226c0e660e646e85c40146694118f5e80200c6a240dacd  40_operator_workflows/agent_entry_prompts/31_blocked_test_repair_01_test_infrastructure_agent_prompt.md
09cbecd4e08592e9a7d1f21add9319263998992b6b96a12793a3e7794a702146  40_operator_workflows/agent_entry_prompts/40_fail_remediation_01_fail_rework_coding_agent_prompt.md
da873a3cd343db0e20cab17646d0ea4d8d32ed7b00374c007e10f909e38a69dd  40_operator_workflows/agent_entry_prompts/50_orchestration_01_gate_orchestrator_prompt.md
85634ec798cff28f3eeaa3a9879a70b8a12e7af91f5ee6c31d11d650102c6399  40_operator_workflows/agent_entry_prompts/README_40_agent_entry_prompts.md
26b3d9253cf46b0b583837c4609c09c5f96bb6b8ba29793c2c3cea9475e2e34a  40_operator_workflows/tools/gate_authority.py
fee11adb052ebd147c8e248cd539bdbaca3c255e20fa6fcaa8b2682075a4e8df  40_operator_workflows/tools/instantiate_agent_entry_prompts.py
4a3fc82e1310f317e7cc78a96fe6af2d101fe27695e66063dcc2afba58f4a1ce  40_operator_workflows/tools/test_gate_authority.py
22d9bfa23800b85d7c1acc2a429c9ebfcd02f6ec82795c609a478ffeb9c383d0  40_operator_workflows/tools/test_issue26_s06.py
5305c44947bdbf03d9fedb9fbcbaf252e4638f7c552a9ca54744b502577b0f71  40_operator_workflows/tools/test_prompt_materialization.py
a6d4ce303b6a0c4f7e526cd71c035122b8ae93ea022ecfd2ca5f33a3d89339d5  40_operator_workflows/tools/test_published_template_integration.py
78e10e5d62f5a0aab996a89541853689204782fe4db8f7b640e6a8a3d888036d  40_operator_workflows/tools/test_readiness_integration.py
a8a5c66f20be9d019a0661f73005a936ce7559020d5c912791816803c0a2dc69  40_operator_workflows/tools/test_runner_lifecycle.py
1307ad5de4bbc6a490e1636b561b6677b675209e557261d62876658aa792db1e  40_operator_workflows/tools/test_workflow_evidence.py
0858b2b75d0b24d9f560feedb2b666148e414632af8c36215f80e4ad5c580c03  40_operator_workflows/tools/test_workflow_metadata.py
9e2f90650fbd3f706b837657fb1cb5a21cd35e09cbf4f311f5d328a9f88254c8  40_operator_workflows/tools/validate_agent_execution_readiness.py
608119e3a980b9a088a05173ad6aa2583d1cd8d00960923fe131db9e9ad8c6dd  40_operator_workflows/tools/workflow_evidence.py
c4f65a9fa1530d781ab7e252ec75e4e06a9eacfa4b30c33f20d5ee622852d5a7  40_operator_workflows/tools/workflow_metadata.py
```
