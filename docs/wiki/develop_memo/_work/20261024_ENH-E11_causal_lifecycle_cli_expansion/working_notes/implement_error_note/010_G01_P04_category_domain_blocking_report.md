# ENH-E11 G01 / P04 / Trial 01 再実行停止報告

| 項目 | 記録 |
| --- | --- |
| 実行結果 | `BLOCKED_CONTRACT_AMBIGUITY` |
| 実行ブランチ | `feature/ariadne_mvp_e11` |
| `START_SHA` | `56889493d101b6c3c3a13a37dcd7cfd713dbf73a` |
| S10 凍結 SHA | `a7003b359444af64cad0edbade0341243653a8bf` |
| S11 承認 | `DEC-G01-P04-001-S11-REAUTH-01` |
| P01 チェックポイント | `9bff61f0eae25236f95f31f2cd3e7c81291f0167` |
| P03 チェックポイント | `858c9f73366036a2d1445e558135cd521f611462` |
| P04 チェックポイント | なし |

## 実行前確認

- 指定リモートから fast-forward で同期し、作業ツリーがクリーンであることを確認した。正式 09・S10・S11 の承認記録 229・230・231 を照合した。凍結後の差分は S10・S11 の承認記録だった。
- P01 と P03 のチェックポイントが HEAD の祖先であることを確認した。Trial 01 の 08 remediation や既存 P04 チェックポイントは見つからなかった。
- 凍結時・HEAD・作業ツリーの `uv.lock` の Git blob は `2b83110e86b26b7969fbddf8f98a727370ae19f7`。実ファイルの SHA-256 は `1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb`。

## 停止理由

改訂済み P04 §6.4 は、`chisq`・`gsq` の実行前に、宣言済みカテゴリ集合に照らして Dataset の符号を検証し、宣言された全条件付きカテゴリ組み合わせを検査するよう求めている。観測件数がゼロの層や、いずれかのセルの期待度数が 5 未満の層は拒否対象となる。 [P04 契約](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/06_G01_P04_fci_backend_oracle.md)

凍結済み P1-M06 Design スキーマでは、各変数に `name` と `measurement_scale` のみを許容している。カテゴリ集合を宣言するフィールドや、別の正規入力から取得する規則を特定できなかった。たとえば、宣言されるカテゴリが `0, 1, 2` で Dataset に `0, 1` だけが現れる場合、観測値から集合を推定するとカテゴリ `2` に対応する空の層を検出できない。この例は契約上の検討で、FCI の実測結果はない。 [Design スキーマ](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/23_api_interface_design/schema_drafts/e11_p1_m06_fci_design_profile_v1.schema.json)

## 実行済み確認

`.venv/bin/python` でインストール済みの `causal-learn` 0.1.4.8 を確認し、`causallearn.search.ConstraintBased.FCI.fci` を import して `inspect.signature` で `node_names` を含むシグネチャを確認した。import 時に Matplotlib は既定の設定ディレクトリに書き込めず、`/tmp` の一時キャッシュを作成した。

## 再開条件と実施状況

正式変更管理で、カテゴリ集合の正規入力元と表現、Dataset の整数符号との照合規則、宣言済みカテゴリや条件付き層に観測がない場合の扱いを確定する。凍結契約を改訂する場合は、正式 09 承認、S10 再凍結、別個の S11 再承認を経て実行前確認をやり直す。

実装前に停止した。停止時点で未コミットの変更はなかった。P04 の focused verification、FCI fit、公式 Package レポート、チェックポイント、コミット、push は未実施。
