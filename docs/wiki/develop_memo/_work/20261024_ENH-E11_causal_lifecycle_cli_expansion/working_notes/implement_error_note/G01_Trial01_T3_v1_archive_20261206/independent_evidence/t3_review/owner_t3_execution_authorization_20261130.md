# ENH-E11 G01 / Trial 01 T3 Owner 実行承認記録

2026-11-30 JST。Owner がこの会話で G01 / Trial01 の正式 T3 実行を承認し、CPU 時間上限を48 core-hours、wall 上限を50時間に変更した。Owner 記録274、独立 S09/B05 の正式判定、事前登録と非正式 preflight を適用する。RAM 1 GiB、並列1、DGP、K/R/n、正式 seed、科学合否条件と失敗分母は承認済みの条件を適用する。Fixed Trial Candidate は `ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96`。

| 項目 | 承認前 | 今回の承認対象 |
| --- | --- | --- |
| CPU 上限 | 144000秒（40 core-hours） | 172800秒（48 core-hours） |
| Wall 上限 | 151200秒（42時間） | 180000秒（50時間） |
| 登録 JSON SHA-256 | `7ee3fe702680710bc0e2569f1e302a342762bed695dbfb033f4e577e27dfbb9f` | `014d105d3e5f76a9902feaa8ac4b0a138acd4ad3c89adedf8f852152a35fba9a` |
| Runner SHA-256 | `de80ac1fb7d9fd04608ab756edf7716d045df724dbc6fc144a15fbdaa0aad660` | `afd41b494f9eef30923f1cddaac694535571041b0cb050f75bbf95d371f80a52` |

登録 JSON は時間上限2項目と Runner の識別ハッシュだけが変わった。Runner は承認済み登録から時間上限を読み込む。実行前に正式データを生成せず同一性だけを照合するモードを追加し、2026-11-30 に別 systemd service で一致を確認した。元の9セルの動作確認結果と科学手順を保持している。以下の文字列は今回の会話における Owner の承認を Runner が読み取るための転記。 [承認前登録](t3_registration_pre_authorization.json) · [実行対象登録](t3_registration.json) · [実行環境照合結果](execution_identity_check_20261130.json)

T3_EXECUTION_AUTHORIZED
T3_REGISTRATION_SHA256=014d105d3e5f76a9902feaa8ac4b0a138acd4ad3c89adedf8f852152a35fba9a
