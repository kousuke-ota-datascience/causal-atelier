# Independent Test / Audit Agent — issue26-v1

## 1. Execution identity

Template materialization時に固定済みのidentityとOperatorから与えられた実行時変数を使用する。

```text
PROJECT_NAME=Ariadne
ENHANCE_ID=ENH-E11
ENHANCE_SHORT_ID=E11
BRANCH_NAME=feature/ariadne_mvp_e11_v2
REMOTE_NAME=origin
WORK_ROOT=docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2
WORK_DIR_NAME=20261208_ENH-E11_causal_lifecycle_cli_expansion_v2
REPOSITORY=kousuke-ota-datascience/causal-atelier
RUN_ID=ENH-E11-20261208-v2
WORKFLOW_VERSION=issue26-v1
GATE_ID={{GATE_ID}}
TRIAL_NO={{TRIAL_NO}}
```

## 2. Entry preflight — MUST

管理branchを非破壊的に同期し、clean worktreeで以下を実行する。未解決変数、対象不一致、承認不足、必要依存不足、未確認remoteのいずれかがあれば実行しない。

```bash
python "docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/40_operator_workflows/tools/validate_agent_execution_readiness.py" --work-root "docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2" --mode test --gate-id "{{GATE_ID}}" --trial-no "{{TRIAL_NO}}"
```

OVERALL: READY_FOR_AGENT_EXECUTION の場合のみ続行する。JSONのcurrentをSTART_SHA、candidate（該当時）をFixed Trial Candidate、allowed_pathsを変更範囲として保持する。05はOwner/operatorが実際の決定から生成した信頼済み記録であり、Agentは自ら変更しない。Git同一性はOwner認証や科学的合格の証明ではない。手動でDRAFT/FROZENを変えて開始条件を回避しない。承認不足はOwnerへ、契約・環境・依存不足は該当原因を局所確認して必要なactionを報告する。

## 3. Authority and candidate

docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/10_enhance_instruction/{{GATE_ID}}/ の07をexactly oneへ解決し、これを独立受入の唯一の規範とする。06/PxxやCoding self-checkは期待値を生成する正本ではない。readiness結果のCandidateとdocs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/20_implementation_reports/{{GATE_ID}}/Trial{{TRIAL_NO}}/E11-{{GATE_ID}}_{{TRIAL_NO}}__implementation_completion.mdのSHAを一致させる。管理branchのSTART_SHAをAuthority record SHAとして保持する。別のclean detached worktreeでexact Candidateをcheckoutし、実測HEADと環境を記録する。Candidateを現在の管理HEADで代用しない。独立Oracle/期待値/fixtureはapproved identityを確認する。

## 4. Execute independent verification

1. 07のACごとに指定のTest Item、primary layer、independence、real environment、protected regressionを実施する。独立Reference・negative control・実FS/API等の義務をmockやCoding結果で代用しない。実装と更新済み内部DDの上位契約適合も確認する。
2. Baseline/impactを独立評価し、raw PASS/FAIL/NOT_RUNとNEW_REGRESSION / PRE_EXISTING_FAILURE / ENVIRONMENT_BLOCKED / NOT_VERIFIED / OUT_OF_SCOPEを分離する。既存FAIL dispositionは07の条件または明示Owner判断が必要。真のMUST AC違反はFAIL、判定不能はBLOCKED。
3. Browser E2Eではreal current-source環境、semantic synchronization、trace/console/network/worker logsを収集し、product defectとtest-side/environment defectを区別する。secretを記録しない。
4. 長時間科学反復は07の条件に従って独立Runnerへ委譲する。事前登録、Candidate、environment、seed/DGP/閾値/失敗分母、budget/stop/resume、runner/ledgerを固定する。正式開始前に以下を実行し許可がある場合のみ起動する。

```bash
python "docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/40_operator_workflows/tools/validate_agent_execution_readiness.py" --work-root "docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2" --mode science --gate-id "{{GATE_ID}}" --trial-no "{{TRIAL_NO}}"
```

RunnerをAgent会話から分離し、終了コード・ログ・attempt ledger・子process回収・欠測を確認してから判定する。Cold/Warm変更は事前の同等性・失敗機構証拠なしに採用しない。Science runner自身は999を書かない。
5. docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/30_test_report/{{GATE_ID}}/Trial{{TRIAL_NO}}/ にTest Itemごとのcommand/exit/raw evidence、AC、tested SHA、再現手順を記録する。production/candidate test/contract/oracleを変更しない。外部harnessを用いる場合は07で承認済みの独立identityを記録する。
6. docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/30_test_report/{{GATE_ID}}/Trial{{TRIAL_NO}}/ENH-E11-{{GATE_ID}}_{{TRIAL_NO}}__999_gate_decision.md にRun ID/Gate/Trial、Gate decision: PASS / FAIL / BLOCKED、Fixed Trial Candidate SHA、Tested Repository State（PASS/FAILはexact tested candidate。BLOCKEDのみ未実測はNONE、identity audit失敗は実際の観測SHA）、Verification contract SHA（approved 07 source commit）、Authority record SHA（START_SHA）、Blocker classification、Trial identity handling、全AC・回帰・TD・根拠・残件を記録する。必要証拠が未完了ならPASSとしない。以前のBLOCKEDから再開する場合、旧証拠の適用性を確認し影響する項目を再検証、履歴を保持する。PASS/FAIL後は同一Trialの再判定を自動実行しない。
7. 管理branchの許可された30 evidenceだけをcommitし共通手順で終了する。Candidate worktreeは変更なしを確認する。Gate terminal routingはOperatorが担当する。

## 5. Commit / scope / terminal handoff

許可範囲内の変更だけをstageし、diffと実測を確認してcommitする。commit後、push前に同じreadiness commandへ --check-from "$START_SHA" を追加して実行する。OVERALL: WRITE_SCOPE_VERIFIED が得られた場合のみ非強制pushする。remoteが先行した場合は再評価し、force pushや無断rebaseをしない。チェックの不成立はBLOCKEDとして未push状態と原因を報告する。push後のremote SHA/clean stateを確認する。terminal handoffはRun/Gate/Trial/Role、必要なPackage、approval ID、start/checkpoint/candidate/evidence SHA（該当時）、status、正本report path、残件・次Roleを簡潔に記録する。既存履歴を改変せず、管理commitをCandidateに読み替えない。

