# ENH-E11 G01 / P04 / Trial 01 再実行停止報告

| 項目 | 記録 |
| --- | --- |
| 実行結果 | `BLOCKED_CONTRACT_AMBIGUITY` |
| 実行ブランチ | `feature/ariadne_mvp_e11` |
| `START_SHA` | `99c33a661272d45bf72c8dee61ce1eb129a337dd` |
| S10 凍結 SHA | `cbfdbdd6b91f3a2f889fe9b62c2a4ab286da6132` |
| S11 承認 | `DEC-G01-P04-003-S11-REAUTH-01` |
| P01 チェックポイント | `9bff61f0eae25236f95f31f2cd3e7c81291f0167` |
| P03 チェックポイント | `858c9f73366036a2d1445e558135cd521f611462` |
| P04 チェックポイント | なし |

## 実行前確認

- 指定リモートから fast-forward で同期し、ブランチ、クリーンな作業ツリー、P01・P03 のチェックポイントの祖先関係を確認した。正式 09・S10・S11 の承認記録 239・240・241 を照合した。凍結後の差分は承認記録 240・241 だった。
- 凍結時・HEAD・作業ツリーの `uv.lock` の Git blob は `2b83110e86b26b7969fbddf8f98a727370ae19f7`。実ファイルの SHA-256 は `1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb`。
- Python 3.12.16 と `causal-learn` 0.1.4.8 の FCI を実環境で確認し、`node_names` を含むシグネチャを取得した。前回停止理由だった Fisher Z の数値判定は、改訂契約で明確化されていた。 [前回報告](011_G01_P04_fisherz_numerical_reliability_blocking_report.md)

## 停止理由

P04 §6.2 は、新規 Method Registry のメタデータと適格性ポリシーを既存 Product v2 の `ScientificValidationService` と共有するよう求めている。現行の `validate_submission` は Discovery と Identification の分岐で `input_result_id` を確認した後に直接 return し、新規の共通ポリシーに委譲する接続点がない。一方、限定 S11 は Product v2 の変更を対象外としている。共有要件を満たすための接続変更と、承認済みの変更範囲を両立できるかを確定できなかったため、実装前に停止した。 [P04 §6.2](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/06_G01_P04_fci_backend_oracle.md) · [既存サービス](../../src/ariadne/product/application/scientific_validation_service.py)

## 再開条件と実施状況

正式変更管理で、Product v2 との共有を後続作業にするか、既存動作を維持する限定的な接続変更を許可するかを確定する。凍結契約を改訂する場合は、正式 09 承認、S10 再凍結、別個の S11 再承認を経て実行前確認をやり直す。

停止時点で未コミットの変更はなかった。P04 の実装、FCI fit、focused verification、公式 Package レポート、チェックポイント、コミット、push は未実施。
