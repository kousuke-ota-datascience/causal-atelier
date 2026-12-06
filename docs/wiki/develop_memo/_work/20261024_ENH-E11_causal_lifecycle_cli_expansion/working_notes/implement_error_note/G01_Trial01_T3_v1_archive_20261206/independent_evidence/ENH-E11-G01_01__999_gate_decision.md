# ENH-E11 G01 Trial 01 Test Item 999 — 置換候補の独立判定

| 項目 | 記録 |
| --- | --- |
| Gate Decision | **BLOCKED** |
| Blocker code | `BLOCKED_PREREQUISITE` |
| 昇格可否 | `PROMOTION_NOT_ALLOWED` |
| 検証日 | 2026-11-29（JST） |
| 開始 HEAD | `b0a6b94ee8d43299d216638e8cbca267130c9e49` |
| 置換 Fixed Trial Candidate / 実行 HEAD | `ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96` |
| 旧固定候補 / 独立判定 | `72bcd6acaab6caf48827bf2bb6cd5e249afd658b` / `2e56c2a04f4d11d10fdcb7b3ad5c148ab6747d91` |
| 現行 S10 / 限定 S11 | `4a355403c2a66a76a6e2965e16fdf7637258e33e` / `af304408e6daa37d395e0dc6ca2ba0c173cadd65` |
| 現行 Gate 07 blob | `88482fe1f1517a20875657d14011209985cb296f` |

Owner 記録272/273の限定認可、現行 Gate 07/正式09と Completion Report を照合し、固定候補そのものを clean detached HEAD で検証した。前回の 999 は旧独立証拠コミットで参照でき、以前の各 Item 記述も履歴として保持している。 [改訂 Gate 07](../../../10_enhance_instruction/G01/07_Ariadne_ENH-E11_G01_test_instruction.md) · [正式09](../../../10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P01-003_Gate_Contract_Amendment.md) · [Owner 記録273](../../../00_enhance_background/Revised_requirements_definition_documents/combined_review/273_20261125_g01_p01_003_s11_owner_authorization.md) · [独立実測証跡](independent_p01_003_replacement_evidence.md)

## Test Item 判定

| Item | 観測対象 | 置換候補の結果 |
| --- | --- | --- |
| [001](ENH-E11-G01_01__001_candidate_identity.md) | 候補同一性・承認鎖 | PASS |
| [002](ENH-E11-G01_01__002_strict_study_dispatch.md) | Strict Study・dispatch | PASS |
| [003](ENH-E11-G01_01__003_contentref_root.md) | ContentRef・TrustedRoot | PASS |
| [004](ENH-E11-G01_01__004_graph_pag_fidelity.md) | PAG・typed provenance | PASS |
| [005](ENH-E11-G01_01__005_canonical_jcs.md) | Canonical JCS・S09-JCS-01 | PASS |
| [006](ENH-E11-G01_01__006_atomic_publish.md) | Atomic publish・abort state | PASS |
| [007](ENH-E11-G01_01__007_bundle_readback.md) | Bundle readback・Factory | PASS |
| [008](ENH-E11-G01_01__008_discover_only_envelope.md) | DISCOVER-only envelope | PASS |
| [009](ENH-E11-G01_01__009_fci_api_eligibility.md) | FCI API・数値適格性 | PASS |
| [010](ENH-E11-G01_01__010_graph_a_reference.md) | 独立 GRAPH-A / B05 / T3 | BLOCKED |
| [011](ENH-E11-G01_01__011_bk_latent_negatives.md) | BK・潜在非識別性 | PASS |
| [012](ENH-E11-G01_01__012_cli_error_privacy.md) | CLI errors・Privacy | PASS |
| [013](ENH-E11-G01_01__013_product_scope_regression.md) | Product・Scientific Core 保護回帰 | PASS |

## Acceptance Criteria と最終ブロッカー

| AC | 判定 | 根拠 |
| --- | --- | --- |
| AC-01 | PASS | Strict Study・Method・ContentRef と実 Python 3.12 Schema。 |
| AC-02 | PASS | PAG 形式・identity と JCS バイト列。precision=6 の失敗を旧版で再現し、置換候補では回避。 |
| AC-03 | PASS | 実 ext4 の no-clobber・Privacy・Reader、通常/制限 context の相互読取り、旧バンドルの byte 保存と不整合を拒否。 |
| AC-04 | BLOCKED | 3 CI の実 API と適格性、非 null BK の拒否を確認。正式独立 B05 の参照・科学証拠の受入と T3 が未充足。 |
| AC-05 | PASS | 実 Graph-positive、strict synthetic negative と旧 Product の対象回帰。 |
| AC-06 | BLOCKED | 001 と JCS 修正の独立再確認は PASS。独立 S09 全体の正式受入と、全科学証跡が未充足。 |

S09-JCS-01 は旧・新の独立対照、RFC の既知値と caller context 不変、実 ext4 の旧・新 readback で修正を確認した。独立 S09 全体の正式判定にはこの実測を反映する必要がある。

010では正確な CI・faithfulness と MAG/PAG の参照を見直し、補足 T2 は旧と同じデータ18セルで再実行した。全セルの fixture SHA と outcome count が一致。B05 の正式受入は未確認。T3 の K=33 は計画値の承認に限られ、別途承認された事前登録と正式測定が揃うまで BLOCKED。T3 は未実行。 [010](ENH-E11-G01_01__010_graph_a_reference.md)

## Protected regression / Transition Debt

選定必須集合の実測は **274 passed / 2 deselected / 11 warnings / exit 0**。LightGBM 依存ガードは旧 baseline と置換候補で同じ FAILを再現して `PRE_EXISTING_FAILURE`。 `TD-G01-LEGACY-DEPENDENCY-GUARD-01=OPEN`。Navigation の入力不変・影響範囲外を再確認し、履歴の Node 未検出は保持。旧因果 Runtime operation stage/input matrix は対象集合に含めた。 [013](ENH-E11-G01_01__013_product_scope_regression.md)

Bridge は `UNFULFILLED / DEFERRED_TO_G10_P05`、BK-positive と真正な `SCI_NO_ADMISSIBLE_PAG` の生成は既存の延期範囲。G01 は Local 単一 Policy・非 null BK 拒否と synthetic envelope の該当対照を再検証した。 [Owner 記録271](../../../00_enhance_background/Revised_requirements_definition_documents/combined_review/271_20261124_g01_acceptance_001_owner_freeze.md)

`PROMOTION_NOT_ALLOWED` を維持する。実装・テスト・凍結契約への変更は0件。

## Owner 記録274 適用後の追補判定

独立 S09（G01/common と関連依存）は **PASS**。S09-JCS-01 は置換候補での対照証拠により CLOSED。独立 B05（参照・母集団 CI・評価範囲）は **PASS**。T3 の事前登録を確定し、非正式 preflight を完了した。正式 T3 の実行承認と定量証拠が残るため、010 と AC-04、AC-06 の最終受入は **BLOCKED**。Gate 999 は `BLOCKED_PREREQUISITE`、`PROMOTION_NOT_ALLOWED` を維持する。 [独立 S09/B05 正式判定・最終 T3 事前登録](t3_review/independent_s09_b05_t3_preregistration.md)

## 2026-11-30 T3 実行承認

Owner の正式 T3 実行承認を記録した。定量証拠の独立評価が完了するまで Gate 999 は **BLOCKED**（`BLOCKED_PREREQUISITE`）、昇格は `PROMOTION_NOT_ALLOWED`。 [実行承認](t3_review/owner_t3_execution_authorization_20261130.md) · [実行手順](t3_review/t3_execution_runbook_20261130.md)

## 正式 T3 終了後の独立判定

**BLOCKED**（`BLOCKED_INCOMPLETE`）。`PROMOTION_NOT_ALLOWED`。 [正式 T3 独立判定](t3_review/t3_formal_independent_decision.md)
