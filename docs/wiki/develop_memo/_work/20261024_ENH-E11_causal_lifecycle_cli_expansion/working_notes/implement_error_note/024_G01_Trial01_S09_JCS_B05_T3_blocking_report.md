# ENH-E11 G01 / Trial 01 S09・B05・T3 Blocking report

| 項目 | 状態 |
| --- | --- |
| 現行 G01_999 | `BLOCKED_PREREQUISITE` / `PROMOTION_NOT_ALLOWED` |
| 固定候補 | `72bcd6acaab6caf48827bf2bb6cd5e249afd658b` |
| 改訂受入凍結 | `211f8b75245b849c2a4b2c057d656ef191df4d28`（AMD-E11-G01-ACCEPTANCE-001） |
| 審査時 HEAD / 現行999の証跡コミット | `2e56c2a04f4d11d10fdcb7b3ad5c148ab6747d91` |

前回の 022 以降に実施した S09・B05 審査と補足 T2 に基づき、再現済みの指摘と、正式受入に必要な判断・実測を記録する。 [前回の Blocking report](022_G01_Trial01_revised_acceptance_science_blocking_report.md) · [S09・B05 審査と T3 事前登録案](023_G01_Trial01_independent_S09_B05_T3_preregistration.md) · [現行 999 Gate Decision](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/30_test_report/G01/Trial01/ENH-E11-G01_01__999_gate_decision.md)

## 残るブロッカー

| 項目 | 判定根拠と完了条件 |
| --- | --- |
| 独立 S09 — `S09-JCS-01` | 同じ入力 `{"alpha":0.123456789}` が Decimal 精度6で `{"alpha":0.123457}` に正規化され、SHA-256 も変わる。共通 JCS の決定性（07-04、NFR-029）に対する再現済みの指摘であり、Study request hash、Manifest、Reader の照合に関係する。Owner が処置方針を決め、適用候補で決定性、既存 bundle の読戻し、関連回帰を確認して S09 を再判定する。 |
| 独立 B05 — Test Item 010 | 観測・潜在 collider の母集団 CI、faithfulness、MAG/PAG の端点を独立に検算した。非時系列の潜在 DGP 拡張、二値 DGP、mediator 対照を正式な受入範囲に採用するか Owner が判断し、Reviewer が参照とセルの適用性を確認する。 |
| T3 — 事前登録承認・正式実測 | セル、指標・閾値、K/R、seed、停止規定、予算を確定し、承認済み登録に従って候補を固定した上で全反復を実行する。正式実行は未着手。 |

[新規反例・Pilot・R 計算の実測証跡](023_G01_Trial01_S09_B05_T3_evidence.md) · [S09 審査対象の SHA 照合](023_G01_Trial01_S09_inventory.json) · [改訂 Gate 07](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/07_Ariadne_ENH-E11_G01_test_instruction.md)

## 実測と Owner 判断

- 対象の ABI・互換性テストは8件通過。JCS の指摘については、実行コンテキストに依存しない共通 codec の修正を別途認可し、影響範囲を独立に検証する案を推奨する。代案はサポートするコンテキストを正式な契約で限定する案で、既存の決定性要件の再審議が必要。
- 補足 T2 は Fisher Z・χ²・G² を含む18セルで各100反復。二値 mediator の n=512 は、χ²・G² の両方で各100反復が期待度数不足により拒否された。この結果は T3 の標本サイズを選ぶ根拠に使い、正式結果の分母からは分離する。
- T3 は **n=2,048、9セル、K=33、各6,000反復**を推奨。K=33 は collider の強制端点6比較を含み、K=27 案は同じ9セルで端点指標を報告扱いにする。推奨予算は cold worker の実測に基づく **40 core-h、42 wall-h、RAM 1 GiB、並列1**。 [判定案と代替案](023_G01_Trial01_independent_S09_B05_T3_preregistration.md)

## 再判定条件

JCS 指摘の処置と独立 S09 の結果、正式な B05 の受入、承認済み T3 事前登録と完遂結果を揃え、対象候補への適用性を確認した上で `999_gate_decision` を再判定する。
