# Entry Prompt variable conventions — issue26-v1

## 1. 固定値

- PROJECT_NAME = Ariadne
- ENHANCE_ID = ENH-E11
- ENHANCE_SHORT_ID = E11
- BRANCH_NAME = feature/ariadne_mvp_e11_v2
- REMOTE_NAME = origin
- WORK_ROOT = docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2
- WORK_DIR_NAME = 20261208_ENH-E11_causal_lifecycle_cli_expansion_v2
- REPOSITORY = kousuke-ota-datascience/causal-atelier
- RUN_ID = ENH-E11-20261208-v2
- WORKFLOW_VERSION = issue26-v1

WORK_ROOTはrepository-relative path、RUN_IDは実行履歴を分離するunique instance identity。WORKFLOW_VERSIONはtemplate toolと一致させる。固定値を一度materializeしてGitへ記録し、過去instanceを暗黙に上書きしない。

## 2. Runtime identity

HumanはGate（Gxx）、Trial（01–99）、Package（P01–P99、packageのみ）と対象Entry Promptを指定する。roleはPrompt/--modeで決まる。SHA、承認ID、正本pathはreadinessとGitから導出する。REMEDIATION_PACKAGE_IDはRxx専用経路が定義された場合のみ用いる。現direct 40はconsolidated singleのみ。実行不能は推測せずBLOCKED。
