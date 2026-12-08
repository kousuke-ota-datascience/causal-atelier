# Gate Orchestrator — issue26-v1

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
python "docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/40_operator_workflows/tools/validate_agent_execution_readiness.py" --work-root "docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2" --mode orchestrator --gate-id "{{GATE_ID}}" --trial-no "{{TRIAL_NO}}"
```

OVERALL: READY_FOR_AGENT_EXECUTION の場合のみ続行する。JSONのcurrentをSTART_SHA、candidate（該当時）をFixed Trial Candidate、allowed_pathsを変更範囲として保持する。05はOwner/operatorが実際の決定から生成した信頼済み記録であり、Agentは自ら変更しない。Git同一性はOwner認証や科学的合格の証明ではない。手動でDRAFT/FROZENを変えて開始条件を回避しない。承認不足はOwnerへ、契約・環境・依存不足は該当原因を局所確認して必要なactionを報告する。

## 3. Read-only routing

Gate 06のExecution mode、Required packages、Depends onとcurrent 05 authority record、canonical 20/30 evidenceで現在地を解決する。P00/README/旧Handoffを進捗正本にしない。Orchestrator自身はcode/contract/evidenceを編集しない。

## 4. Route

- 999 PASS/FAIL/BLOCKEDが存在する場合は正本判定に従う。PASSはcurrent Gateの終了であり、次Gateのreadinessは次Gateで判定する。FAILならOperatorが08または09と新Trialのgrantを確定する。BLOCKEDなら原因局所化と許可済みのrepair/resumeを選ぶ。未確定のgrantを推測しない。
- current Trialに正式08があれば40 direct remediation（CONSOLIDATED + SINGLE_EXECUTIONのみ）。Candidate READY_FOR_TESTなら30 Independent Test。
- SINGLE_EXECUTIONなら10 single。WORK_PACKAGEなら未完了かつ依存成立のassigned Packageを一つ選び10 package、全完了後20 Assembly。
- 各Roleを別のreadinessで確認し、実行者へGate/Trial/必要なPackage IDと該当Entry Promptのみを渡す。独立Roleを実際に分離できない場合、Orchestrator自ら結果を独立PASSとして代用せずOperatorへ次のRoleを報告する。
- Agent結果から正本Reportを再取得し、clean/synchronized repositoryで次Roleを判定する。承認・実装・判定を自ら発行しない。追加のprogress/control sheetを作らない。

## 5. Terminal output

現在のRun/Gate/Trial、根拠の正本、実行済みRole、次RoleまたはBLOCKED理由のみを報告する。書込みは行わない。
