# Conditional Blocked Test Repair Agent — issue26-v1

## 1. Execution identity

Template materialization時に固定済みのidentityとOperatorから与えられた実行時変数を使用する。

```text
PROJECT_NAME={{PROJECT_NAME}}
ENHANCE_ID={{ENHANCE_ID}}
ENHANCE_SHORT_ID={{ENHANCE_SHORT_ID}}
BRANCH_NAME={{BRANCH_NAME}}
REMOTE_NAME={{REMOTE_NAME}}
WORK_ROOT={{WORK_ROOT}}
WORK_DIR_NAME={{WORK_DIR_NAME}}
REPOSITORY={{REPOSITORY}}
RUN_ID={{RUN_ID}}
WORKFLOW_VERSION={{WORKFLOW_VERSION}}
GATE_ID={{GATE_ID}}
TRIAL_NO={{TRIAL_NO}}
```

## 2. Entry preflight — MUST

管理branchを非破壊的に同期し、clean worktreeで以下を実行する。未解決変数、対象不一致、承認不足、必要依存不足、未確認remoteのいずれかがあれば実行しない。

```bash
python "{{WORK_ROOT}}/40_operator_workflows/tools/validate_agent_execution_readiness.py" --work-root "{{WORK_ROOT}}" --mode repair --gate-id "{{GATE_ID}}" --trial-no "{{TRIAL_NO}}"
```

OVERALL: READY_FOR_AGENT_EXECUTION の場合のみ続行する。JSONのcurrentをSTART_SHA、candidate（該当時）をFixed Trial Candidate、allowed_pathsを変更範囲として保持する。05はOwner/operatorが実際の決定から生成した信頼済み記録であり、Agentは自ら変更しない。Git同一性はOwner認証や科学的合格の証明ではない。手動でDRAFT/FROZENを変えて開始条件を回避しない。承認不足はOwnerへ、契約・環境・依存不足は該当原因を局所確認して必要なactionを報告する。

## 3. Eligibility and boundary

このRoleはinstanceで明示有効化され、current 999がBLOCKED、classificationがTEST_IMPLEMENTATION_DEFECT / TEST_ORCHESTRATION_DEFECT / TEST_ENVIRONMENT_DEFECT、Trial identity handlingがSAME_TRIALで、限定repair grantがある場合だけ実行する。{{WORK_ROOT}}/30_test_report/{{GATE_ID}}/Trial{{TRIAL_NO}}/{{ENHANCE_ID}}-{{GATE_ID}}_{{TRIAL_NO}}__999_gate_decision.md と参照blocker evidence、07の受入境界を使用する。{{WORK_ROOT}}/20_implementation_reports/{{GATE_ID}}/Trial{{TRIAL_NO}}/{{ENHANCE_SHORT_ID}}-{{GATE_ID}}_{{TRIAL_NO}}__implementation_completion.mdのCandidateを変更しない。repair grantはCandidate paths、protected acceptance assets、canonical 20/30 reports外のtest infrastructureに限定する。

## 4. Repair and handoff

1. blockerのfailure point、actual/expected state、原因を局所的に再現し、scope内の外部harness/bootstrap/environmentを修復する。既存07の独立期待値、assertion、threshold、Candidate source/testを変更しない。候補内testや固定Oracleの変更が必要ならSTOPし、適切な新Candidate/契約改訂の判断を求める。
2. syntax/import、former blocker通過、必要verification point到達、diagnostic capture、candidate identity維持を確認する。Browser操作はobservable semantic stateで同期する。skip/xfail/force-click等で判定を回避しない。
3. 許可されたrepair evidence pathに修正理由、実測結果、harness identity、残件を記録する。独立Agentが使用する外部harnessは07が承認済みのpin/再現ルールに従う。固定独立資産変更は別承認。999/Completionを変更しない。
4. 共通commit手順で終了し、同じGate/Trialの30 Independent Testへ戻す。修復AgentはGate判定を行わない。

## 5. Commit / scope / terminal handoff

許可範囲内の変更だけをstageし、diffと実測を確認してcommitする。commit後、push前に同じreadiness commandへ --check-from "$START_SHA" を追加して実行する。OVERALL: WRITE_SCOPE_VERIFIED が得られた場合のみ非強制pushする。remoteが先行した場合は再評価し、force pushや無断rebaseをしない。チェックの不成立はBLOCKEDとして未push状態と原因を報告する。push後のremote SHA/clean stateを確認する。terminal handoffはRun/Gate/Trial/Role、必要なPackage、approval ID、start/checkpoint/candidate/evidence SHA（該当時）、status、正本report path、残件・次Roleを簡潔に記録する。既存履歴を改変せず、管理commitをCandidateに読み替えない。

