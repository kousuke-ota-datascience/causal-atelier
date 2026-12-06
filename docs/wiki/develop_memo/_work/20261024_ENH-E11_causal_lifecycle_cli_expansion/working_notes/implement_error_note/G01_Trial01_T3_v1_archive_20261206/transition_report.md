# G01 / Trial01 T3-v1 停止・証跡保全と C 案への移行記録

2026-12-06 JST。AMD-E11-G01-T3-001（`490054cffe70a318817dff57a7ed793c85825d87`）を参照した。Owner が採用した C 案は9セル×500件、合計4,500件、必須18比較の方針。正式09審査・改訂受入契約の凍結・別途実行承認は保留。T3-v2 は未開始。 [AMD 記録](09_ENH-E11_G01_AMD-E11-G01-T3-001_Gate_Contract_Amendment.md)

## 停止と件数

T3-v1 の初回は12月2日 09:55 JST に WSL のシャットダウンで終了。継続分は Owner の停止指示に従い12月6日 01:28:26 JST に SIGTERM で終了し、今回確認時には初回・継続とも launcher と worker の MainPID は0。継続 runner の exit code は2、確定した実行状態は `BLOCKED_INCOMPLETE`。

予定54,000件に対して ledger は **4,633行**。中断行2件を含み、中断行を除く実行記録は **4,631件**。最初の O/fisherz セルの0始まり ID が0～4632で連続し、重複・欠落はない。完了セルは0件。正式な定量集計・33比較の判定は未実施。 [元の終了判定の保全写し](G01_Trial01_T3_v1_formal_independent_decision.json)

## 保全と完全性

元の ledger、初回・継続の起動証跡、登録 JSON の両版、承認、ソースハッシュ、実効環境記録、既存独立検証資料を変更せず保全した。このディレクトリに50ファイルの写しを作り、ファイルごとの SHA-256 を検証した。初回の ledger 接頭部2,270行の公開済み SHA-256 と完全一致し、最終 ledger の SHA-256 は停止後判定の値と一致した。登録・初回・継続の実効環境も一致した。初回と継続の起動マニフェストはそれぞれ実行時の Git 証跡・現行ソースと照合した。Fixed Trial Candidate `ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96` の checkout はクリーン。 [完全性マニフェスト](integrity_manifest.json)

記録欠落は初回シャットダウン時の停止 JSON（0バイト）と launcher の exit ファイル。初回の停止は systemd journal の `BLOCKED_INCOMPLETE signal 15` で確認済み。継続分には有効な停止 JSON と launcher exit がある。未完走のため正式集計は存在しない。

## 成績閲覧の確認

今回の確認は行数・ID・中断フラグ・実行状態・ハッシュに限定した。確認できるこの作業の履歴に、有効な v1 グラフ推定結果や科学的途中成績を閲覧・集計した記録はない。12月5日の再開確認では、SIGTERM で中断された1行がツール出力に表示され、規定の失敗算入値 EP/R/A=0、F=1 と入力 digest が見えていた。その行に推定グラフはない。第三者による閲覧履歴は確認不能。

T3-v1 の記録は v1 の履歴として保全する。G01 は `BLOCKED`、`PROMOTION_NOT_ALLOWED`。
