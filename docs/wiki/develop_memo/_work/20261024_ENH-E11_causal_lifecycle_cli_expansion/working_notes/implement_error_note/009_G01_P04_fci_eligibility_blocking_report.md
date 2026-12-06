# ENH-E11 G01 / P04 / Trial 01 停止報告

| 項目 | 記録 |
| --- | --- |
| 実行結果 | `BLOCKED_CONTRACT_AMBIGUITY` |
| 実行ブランチ | `feature/ariadne_mvp_e11` |
| `START_SHA` | `748deb4ba6287bbd1b71e233504c36c6f430e5b7` |
| S10 凍結 SHA | `52e5c60176d6b72c91f839ef267f46657bd380b5` |
| 依存する P01 チェックポイント | `9bff61f0eae25236f95f31f2cd3e7c81291f0167` |
| 依存する P03 チェックポイント | `858c9f73366036a2d1445e558135cd521f611462` |
| P04 チェックポイント | なし |

## 実行前確認

- 指定ブランチ、クリーンな作業ツリー、指定リポジトリへの remote、P04 を含む限定 S11 承認を確認した。現行の担当 P04 契約は凍結時と一致した。
- 凍結時、HEAD、作業ツリーの `uv.lock` の Git blob は `2b83110e86b26b7969fbddf8f98a727370ae19f7` で一致した。実ファイルの SHA-256 は `1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb`。
- P01・P03 の完了記録と、依存チェックポイントが HEAD の祖先であることを確認した。Trial 01 の 08 remediation・既存 P04 チェックポイントは見つからなかった。
- Python 3.12.16 と、インストール済みの `causal-learn` 0.1.4.8 を配布メタデータから確認した。

## 停止理由

P04 §6.4 は FCI 実行前にサンプル数や条件付きカテゴリ支持が不足する入力を拒否するよう求めている。担当契約では、`fisherz`・`chisq`・`gsq` ごとの適格性の判定規則と、どの条件付け集合まで検査するかが定義されていない。たとえば、周辺のカテゴリ集計に十分な観測があっても、ある条件付き層で観測が疎な場合の受理・拒否を一意に決められない。入力を受理して FCI を実行する条件に関わるため、実装前に停止した。 [P04 契約 §6.4](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/06_G01_P04_fci_backend_oracle.md)

## 実行済み検証

```sh
.venv/bin/python -m pytest -q tests/enhancement/enh_e11/g01/contract tests/product/test_cli_contract.py tests/product/test_domain_and_snapshot.py
```

既存の契約・Product 回帰テストは **125 件通過**した。

## 再開条件と実施状況

CI 検定ごとに、実行前のサンプル・支持の判定規則、検査対象の条件付け集合、境界の正例・負例を契約で確定する。凍結契約を改訂する場合は、正式 09 承認、S10 再凍結、別個の S11 再承認を経て実行前確認をやり直す。

停止時点で変更ファイルはなかった。P04 の実装、focused verification、FCI fit、公式 Package レポート、チェックポイント、コミット、push は未実施。
