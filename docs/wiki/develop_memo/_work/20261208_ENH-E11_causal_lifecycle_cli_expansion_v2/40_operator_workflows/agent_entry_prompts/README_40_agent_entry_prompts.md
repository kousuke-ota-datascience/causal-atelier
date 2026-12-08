# Agent entry prompts — routing

TemplateのPromptはauthoring source。instance固有のfixed valuesを展開してから使用する。OperatorはGATE_ID、TRIAL_NO、packageの場合PACKAGE_IDと該当Promptのみを与える。各Promptのreadiness commandが同じtoolを使用する。

| Mode | Prompt | Eligibility |
|---|---|---|
| single | 10_normal_execution_01_single_execution_coding_agent_prompt.md | SINGLE_EXECUTION |
| package | 10_normal_execution_02_work_package_coding_agent_prompt.md | Assigned Pxx + prerequisites |
| assembly | 20_candidate_assembly_01_work_package_candidate_assembly_agent_prompt.md | All required checkpoints |
| test | 30_independent_verification_01_test_agent_prompt.md | Fixed Candidate and independent grant |
| repair | 31_blocked_test_repair_01_test_infrastructure_agent_prompt.md | Conditional instance + explicit grant + BLOCKED SAME_TRIAL |
| remediation | 40_fail_remediation_01_fail_rework_coding_agent_prompt.md | Current 08 consolidated single + formal FAIL |
| orchestrator | 50_orchestration_01_gate_orchestrator_prompt.md | Read-only grant |
| science | 30 Independent Test内のscience mode | exact Candidate + approved registration + execution grant |

01/02はnormal Coding、20はAssembly、30は独立判定、31は限定test-side修復、40はformal FAIL後の08、50はread-only routing。31はdefaultでinstance化しない。すべてのroleで05の実効grantを確認し、権限外を推測で補完しない。完了状態はcanonical 20/30から取得し、P00やterminal messageを代用しない。
