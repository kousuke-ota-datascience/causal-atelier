# Work Package Coding Agent — issue26-v1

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
PACKAGE_ID={{PACKAGE_ID}}
```

## 2. Entry preflight — MUST

管理branchを非破壊的に同期し、clean worktreeで以下を実行する。未解決変数、対象不一致、承認不足、必要依存不足、未確認remoteのいずれかがあれば実行しない。

```bash
python "docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/40_operator_workflows/tools/validate_agent_execution_readiness.py" --work-root "docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2" --mode package --gate-id "{{GATE_ID}}" --trial-no "{{TRIAL_NO}}" --package-id "{{PACKAGE_ID}}"
```

OVERALL: READY_FOR_AGENT_EXECUTION の場合のみ続行する。JSONのcurrentをSTART_SHA、candidate（該当時）をFixed Trial Candidate、allowed_pathsを変更範囲として保持する。05はOwner/operatorが実際の決定から生成した信頼済み記録であり、Agentは自ら変更しない。Git同一性はOwner認証や科学的合格の証明ではない。手動でDRAFT/FROZENを変えて開始条件を回避しない。承認不足はOwnerへ、契約・環境・依存不足は該当原因を局所確認して必要なactionを報告する。

## 3. Assigned contract and responsibility

docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/10_enhance_instruction/{{GATE_ID}}/06_{{GATE_ID}}_{{PACKAGE_ID}}_*.md をexactly oneへ解決する。実装のnormative sourceはassigned Pxxのみ。06/07、他Pxx、P00、planning treeを仕様補完のために読まず、必要なeffective constraintsが欠ければ契約不備として停止する。先行Packageのcanonical reportと対象sourceは依存事実として利用する。

指定された内部詳細設計scopeについてA/BをComponent単位で選ぶ。既存適用可能DDは入力として利用・改訂し、未設計部分は新規作成する。科学的意味、機能要求、公開API/Schema、重要Architecture、Privacy、互換性、独立受入は固定する。委譲された内部Class、非公開Interface、内部データ構造、Private Method、局所Refactoringはscope内で自律設計・実装する。設計書を実装と同期させ、理由とfocused verificationを20 reportへ記録する。局所不整合は原因、再現、影響を確認して委譲内で解消する。上位契約変更・権限外・影響不明・重大な選択肢では停止してOwnerへ具体的論点と根拠を提示する。独立07、期待値・Oracle・閾値を仕様補完のために読まず、変更しない。

## 4. Execute and hand off

1. Pxxのentry criteria・scope・依存checkpoint・protected constraintsを確認し、設計・実装・focused verificationを行う。
2. 実装commitをcheckpointとして固定し、docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/20_implementation_reports/{{GATE_ID}}/Trial{{TRIAL_NO}}/packages/E11-{{GATE_ID}}_{{TRIAL_NO}}_{{PACKAGE_ID}}_implementation_checkpoint_report.md にRun/Gate/Trial/Package、実測、変更理由、A/BとDD同期、残件、checkpoint SHAを記録する。
3. docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/20_implementation_reports/{{GATE_ID}}/Trial{{TRIAL_NO}}/packages/E11-{{GATE_ID}}_{{TRIAL_NO}}_{{PACKAGE_ID}}__status.md にRun ID/Gate/Trial/Package、State: PACKAGE_COMPLETE / PACKAGE_IN_PROGRESS / PACKAGE_BLOCKED / INTERRUPTED、Implementation checkpoint SHA（未固定はNONE）を記録する。完了にはPxxのexit criteriaとcheckpoint pathsの実際の状態が必要。Package完了はGate PASSでもFixed Candidateでもない。
4. 他Package/Completion/独立証拠を更新しない。共通commit手順で終了する。Operatorが次の依存解決済みPackageまたは20 Assemblyへ進める。

## 5. Commit / scope / terminal handoff

許可範囲内の変更だけをstageし、diffと実測を確認してcommitする。commit後、push前に同じreadiness commandへ --check-from "$START_SHA" を追加して実行する。OVERALL: WRITE_SCOPE_VERIFIED が得られた場合のみ非強制pushする。remoteが先行した場合は再評価し、force pushや無断rebaseをしない。チェックの不成立はBLOCKEDとして未push状態と原因を報告する。push後のremote SHA/clean stateを確認する。terminal handoffはRun/Gate/Trial/Role、必要なPackage、approval ID、start/checkpoint/candidate/evidence SHA（該当時）、status、正本report path、残件・次Roleを簡潔に記録する。既存履歴を改変せず、管理commitをCandidateに読み替えない。

