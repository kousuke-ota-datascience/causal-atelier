# ENH-E11 旧G01 archive reference

## 1. 保存境界

- Issue: [#26](https://github.com/kousuke-ota-datascience/causal-atelier/issues/26)
- Historical work branch: feature/ariadne_mvp_e11（旧報告記載。現在のrefは取得時404）
- Archive branch: archive/ariadne_mvp_e11、確認時HEAD `b19f685d8f464a06dadbc2afd976c108b491bc38`。以下は可変branchではなくこのcommitを参照する。
- Workflow改訂開始baseline: prototype/ariadne_mvp / `82ea702021ce453a4e3f32bf4c5a8a6f36621daa`。旧Candidateのコードを取り込む操作は未実施。
- Historical G01 / Trial01: BLOCKED / PROMOTION_NOT_ALLOWED。旧承認は新Workflowの実行許可ではない。

## 2. 契約・候補・証拠

| 対象 | 固定参照または内容 |
| --- | --- |
| 実装契約06 | [06](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/06_Ariadne_ENH-E11_G01_implementation_instruction.md) |
| 検証契約07 | [07](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/07_Ariadne_ENH-E11_G01_test_instruction.md)、999記載の現行07 blob 88482fe1f1517a20875657d14011209985cb296f |
| Freeze / Authorization | S10 4a355403c2a66a76a6e2965e16fdf7637258e33e / 限定S11 af304408e6daa37d395e0dc6ca2ba0c173cadd65（999記載）；[Owner 272](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/272_20261125_g01_p01_003_s10_owner_freeze.md)・[273](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/273_20261125_g01_p01_003_s11_owner_authorization.md) |
| Fixed Trial Candidate | ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96、旧72bcd6acaab6caf48827bf2bb6cd5e249afd658b |
| 実装報告・Package chain | [Completion Report](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/20_implementation_reports/G01/Trial01/E11-G01_01__implementation_completion.md) |
| 独立判定 | [999](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/30_test_report/G01/Trial01/ENH-E11-G01_01__999_gate_decision.md)、旧独立証拠2e56c2a04f4d11d10fdcb7b3ad5c148ab6747d91 |
| T3-v1 | [停止・証跡保全記録](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/working_notes/implement_error_note/G01_Trial01_T3_v1_archive_20261206/transition_report.md)、[integrity manifest](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/working_notes/implement_error_note/G01_Trial01_T3_v1_archive_20261206/integrity_manifest.json) |
| T3-v2 | [AMD-E11-G01-T3-001](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-T3-001_Gate_Contract_Amendment.md)、Owner C policyのみ。正式09審査・凍結・実行承認は未完、未開始 |
| 設計レビュー | [combined_review index](combined_review_index.md) |

## 3. 歴史的判定と残件

999は独立S09/B05 PASSを追補するが、正式T3はBLOCKED_INCOMPLETE、010・AC-04・AC-06は未受入。v1は54,000予定、4,633 ledger行（中断2、実行記録4,631、完了セル0）、正式集計未実施。v2は旧v1と混ぜない。TD-G01-LEGACY-DEPENDENCY-GUARD-01 OPEN、DEFERRED_PRODUCT_POLICY_BRIDGE UNFULFILLED / DEFERRED_TO_G10_P05、BK-positive等の延期を維持する。

## 4. 確認限界と新G01への引継ぎ

上記の判定・件数・停止・ハッシュ検証は保存済み報告の記載であり、本作業で実行環境や50ファイル全てのSHA-256を再計算したわけではない。Archive HEADと主要文書の取得、Git tree上の所在確認を実施。旧branchは変更しない。新G01は新しいWorkflow版・run identity・baseline・上位契約・独立受入条件・認可・Candidate・証拠を確立する。旧要件・基本設計は差分レビュー後に再利用候補とし、旧PASS/認可/科学試行を自動継承しない。
