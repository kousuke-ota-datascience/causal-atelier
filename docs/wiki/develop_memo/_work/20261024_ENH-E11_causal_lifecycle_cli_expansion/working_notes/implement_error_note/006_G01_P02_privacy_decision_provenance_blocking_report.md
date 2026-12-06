# ENH-E11 G01 / P02 / Trial 01 再実行停止報告

| 項目 | 記録 |
| --- | --- |
| プロジェクト | Ariadne |
| 実行結果 | `BLOCKED_CONTRACT_AMBIGUITY` |
| 実行ブランチ | `feature/ariadne_mvp_e11` |
| `START_SHA` | `06726b522faf939c8ea34193d1861bd786092776` |
| 暫定 S10 凍結 SHA | `6df4b94de72a6ec8619f315e55ba7821e1eb157c` |
| 依存する P01 チェックポイント | `9bff61f0eae25236f95f31f2cd3e7c81291f0167` |
| P02 チェックポイント | なし |

## 実行前確認

- Owner 承認 198（正式 09）、199（S10 再凍結）、201（別個の限定 S11）が同じ凍結 SHA を対象とし、P02 / Trial 01 の実行を許可していることを確認した。 [ハンドオフ 203](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/203_20261123_g01_p02_trial01_restart_handoff_after_s11.md)
- 指定リポジトリを向くリモートと指定ブランチを確認した。開始時の作業ツリーはクリーンで、凍結後の差分は承認・監査・運用の管理記録のみだった。
- 凍結時、HEAD、作業ツリーの `uv.lock` の Git blob は `2b83110e86b26b7969fbddf8f98a727370ae19f7` で一致した。実ファイルの SHA-256 は `1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb`。
- P01 の完了記録とチェックポイントの祖先関係を確認した。Trial 01 に正式な Gate FAIL・08 remediation・既存 P02 チェックポイントは見つからなかった。

## 停止理由

改訂済み P02 §6.3 は、Publisher が実際にステージされた Study と成果物、現在の TrustedRoot と実効 UID に基づいてポリシーを再評価し、渡された `PrivacyDecision` と照合することを定めている。同節と G01 07 は、偽造された判断を Manifest・Marker の作成と rename の前に拒否することも要求している。 [P02 契約](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/06_G01_P02_atomic_publication_reader.md) · [G01 テスト指示](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/07_Ariadne_ENH-E11_G01_test_instruction.md)

呼び出し側が正規発行された判断と同じ型・同じフィールド値を持つ判断を生成した場合、再評価と値照合では両者を区別できない。全フィールドが一致すれば受理するのか、正規発行の確認まで必要なのかを契約から一意に判断できなかったため、実装前に停止した。これは契約上の例であり、実行時の観測結果はない。

## 実行済み検証

```sh
.venv/bin/python -m pytest -q tests/enhancement/enh_e11/g01/contract/test_local_codec.py tests/product/test_cli_contract.py tests/product/test_enh_e4_g07_p03_cli_boundary.py
```

P01 の focused tests と既存 Product CLI 回帰の計 76 件が通過した。環境確認では実効 UID 1000 と、作業ディレクトリの ext4 マウントを確認した。P02 の focused tests と実 Linux FS の公開・readback 検証は未実施。

## 再開条件と実施状況

正式変更管理で、同じ型・同じ値を持つ `PrivacyDecision` の受理・拒否条件を確定する。発行元の確認が必要な場合は、Publisher が確認する情報と検証方法を契約およびテスト指示に明記する。凍結契約を変更する場合は、正式 09、S10 再凍結、別個の S11 再承認を経て、実行前確認をやり直す。

停止時点で変更・未コミットファイルはなかった。P02 の実装、公式 Package レポート、チェックポイント、コミット、push は未実施。本ファイルは停止後に依頼された作業報告。
