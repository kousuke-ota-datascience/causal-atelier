# ENH-E11 G01 / Trial 01 正式 T3 継続承認

2026-12-05 JST。Owner 指示「再開せよ」に基づく。同じ候補・登録・seed と試行順序を用い、既存2,270行の直後（O / fisherz / replicate 2270、0始まり）から継続する。既存試行を再実行せず、前回の中断行（同セル、replicate 2269）を技術的失敗と同じ指標 EP/R/A=0、F=1 で予定分母に含める。元の ledger はバイト単位で保持する。

- 登録 SHA-256 `014d105d3e5f76a9902feaa8ac4b0a138acd4ad3c89adedf8f852152a35fba9a`
- 既存 ledger SHA-256 `18885ecf33abbbca8bb6ea56d32a01fd096a8074a678b3ecac0b9ced92dd34e3`
- systemd の旧 cgroup 終了時記録 CPU 3,993.517 秒、wall 4,082.666 秒。残枠を計算する際はそれぞれ 3,994 秒・4,083 秒に切り上げる。登録どおり Linux の単調時計による稼働時間を使用する。
- 合計上限 CPU 172,800 秒（48 core-hours）、wall 180,000 秒（50時間）。継続側の上限 CPU 168,806 秒、wall 175,917 秒。集約 RAM 1 GiB、並列1、各試行 timeout、科学条件および固定候補を引き継ぐ。

T3_CONTINUATION_AUTHORIZED
