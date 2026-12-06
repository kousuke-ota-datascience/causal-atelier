# ENH-E11 G01 / P05 / Trial 01 再実行停止報告

| 項目 | 記録 |
| --- | --- |
| 実行結果 | `BLOCKED_CONTRACT_AMBIGUITY` |
| 実行ブランチ | `feature/ariadne_mvp_e11` |
| `START_SHA` | `9420734f7968bfe85d72c535dd670ed85f753874` |
| S10 凍結 SHA | `ef8e67ffa795e4ab00a4f86b600dac046548f5b4` |
| S11 承認 | `DEC-G01-P05-002-S11-REAUTH-01` |
| S11 記録コミット | `9420734f7968bfe85d72c535dd670ed85f753874` |
| P05 チェックポイント | なし |

## 実行前確認

- 指定リモートと fast-forward で同期した。作業ツリーはクリーンで、S10 は HEAD の祖先だった。凍結後の差分は管理記録 256・257 のみだった。 [限定 S11 承認記録 257](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/257_20261124_g01_p05_002_limited_s11_owner_reauthorization.md)
- 凍結時・HEAD・作業ツリーの `uv.lock` の Git blob は `2b83110e86b26b7969fbddf8f98a727370ae19f7` で一致した。実ファイルの SHA-256 は `1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb`。
- P01〜P04 のチェックポイントが HEAD の祖先であることと、各 Package の完了・検証記録を確認した。

| Package | チェックポイント |
| --- | --- |
| P01 | `9bff61f0eae25236f95f31f2cd3e7c81291f0167` |
| P02 | `3a76a0aa1698037354b284ba7b5a875300473ce6` |
| P03 | `858c9f73366036a2d1445e558135cd521f611462` |
| P04 | `7dcf2061dae3c8832b2b3ec9be6900ad6ee7edb6` |

## 停止理由

AMD-002 は `LocalPublicationPort.abort(*, sink, reason)` を追加し、別 run・別セッションの sink を拒否するよう求めている。変更許可は Port と Adapter への `abort` 追加に限られ、既存の `begin` や具体 Publisher の `abort` の変更、所有権を記録する新規レジストリの追加は対象外である。 [AMD-002](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P05-002_Gate_Contract_Amendment.md)

現行の `begin` が返す sink は run ごとの Publisher に結び付く。Publisher はポリシーを保持するが、発行元 Adapter を保持しない。`abort` の引数にも期待する run やセッションを照合する独立した値がない。このため、同じポリシーを使う別の Adapter が発行した正規 sink には、sink の同一性・ポリシー・状態の検査がすべて通る。現在の変更許可だけでは、契約が求める拒否を確実に実装できないため停止した。 [既存 Publisher / Adapter](../../src/ariadne/interfaces/cli/local_causal/publication.py)

## 実測結果

実 ext4 上で、同じポリシーインスタンスを注入した二つの Adapter から異なる run を開始した。

| 観測項目 | 結果 |
| --- | --- |
| Adapter と run の識別 | 両方とも別 |
| 対応する Publisher が保持する正規 sink との同一性 | 両 sink とも一致 |
| 一方の Adapter が保持するポリシーとの同一性 | 両 sink とも一致 |
| Publisher の状態 | 両方とも `STAGING` |

この試験で観測したのは識別条件まで。追加予定の Adapter `abort` は未実装のため、別 run に対する中止操作は実行していない。試験用 staging は既存の具体 Publisher の `abort` で終了した。

```sh
.venv/bin/python -m pytest -q tests/enhancement/enh_e11/g01 tests/product/test_cli_contract.py tests/product/test_enh_e4_g07_p03_cli_boundary.py tests/product/test_enh_e4_g04_result_artifact_contract.py tests/product/test_domain_and_snapshot.py
```

既存の focused tests と Product 回帰は **207 件通過**。既存の fork に関する非推奨警告が 11 件出た。

## 再開条件と実施状況

正式変更管理で、`abort` が照合する run・セッションの識別情報、発行時の結び付け、別 run の sink を拒否する条件を確定する。発行側の変更が必要な場合は、保護された P02 に対する限定変更を明示的に承認する。

実装前に停止した。停止時点で変更ファイルはなく、P05 の新規 focused verification、公式 Package レポート、チェックポイント、コミット、push は未実施。
