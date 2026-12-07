# Entry Prompt variable conventions — issue26-v1

## 1. 固定値

- PROJECT_NAME = {{PROJECT_NAME}}
- ENHANCE_ID = {{ENHANCE_ID}}
- ENHANCE_SHORT_ID = {{ENHANCE_SHORT_ID}}
- BRANCH_NAME = {{BRANCH_NAME}}
- REMOTE_NAME = {{REMOTE_NAME}}
- WORK_ROOT = {{WORK_ROOT}}
- WORK_DIR_NAME = {{WORK_DIR_NAME}}
- REPOSITORY = {{REPOSITORY}}
- RUN_ID = {{RUN_ID}}
- WORKFLOW_VERSION = {{WORKFLOW_VERSION}}

WORK_ROOTはrepository-relative path、RUN_IDは実行履歴を分離するunique instance identity。WORKFLOW_VERSIONはtemplate toolと一致させる。固定値を一度materializeしてGitへ記録し、過去instanceを暗黙に上書きしない。

## 2. Runtime identity

HumanはGate（Gxx）、Trial（01–99）、Package（P01–P99、packageのみ）と対象Entry Promptを指定する。roleはPrompt/--modeで決まる。SHA、承認ID、正本pathはreadinessとGitから導出する。REMEDIATION_PACKAGE_IDはRxx専用経路が定義された場合のみ用いる。現direct 40はconsolidated singleのみ。実行不能は推測せずBLOCKED。
