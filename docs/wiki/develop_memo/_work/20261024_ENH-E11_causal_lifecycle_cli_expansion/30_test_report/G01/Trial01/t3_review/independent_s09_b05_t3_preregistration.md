# ENH-E11 G01 / Trial 01 独立 S09・B05 正式判定と T3 事前登録

| 項目 | 判定・識別子 |
| --- | --- |
| 独立 S09 — G01/common と関連依存 | **PASS** |
| 独立 B05 — 参照・母集団 CI・評価範囲 | **PASS** |
| T3 | 事前登録確定、非正式 preflight 完了、**Owner 実行承認待ち・正式未実行** |
| Test Item 010 / Gate 999 | **BLOCKED** / `BLOCKED_PREREQUISITE` / `PROMOTION_NOT_ALLOWED` |
| Owner 274 収録 HEAD | `a4b7b670ef6f415e5bce33e5c081bd3880d493b5` |
| 実行対象 Fixed Trial Candidate | `ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96` |
| 11月29日の独立検証証拠 | `69094a3e1d3d07e6dc2a4eb76e67c022dff61bd8` |
| S10 / 限定 S11 | `4a355403c2a66a76a6e2965e16fdf7637258e33e` / `af304408e6daa37d395e0dc6ca2ba0c173cadd65` |
| Gate 07 / Owner 274 の Git blob | `88482fe1f1517a20875657d14011209985cb296f` / `27a3b33b3a62fc7d48d4a1528e10ea29035ffcce` |

実装・契約 Author の成果物を独立審査し、023 と11月29日の実測を今回の解析と照合した。Owner 173 の Gate 単位審査、177 の検証時期、271 の改訂受入、272–273 の JCS 限定改訂、274 の DEC-T3-01/02=A を適用した。既存274件の回帰と T2 18セルの実測を再利用した。 [Owner 274](../../../../00_enhance_background/Revised_requirements_definition_documents/combined_review/274_20261129_g01_t3_preregistration_owner_policy.md) · [Gate 07](../../../../10_enhance_instruction/G01/07_Ariadne_ENH-E11_G01_test_instruction.md) · [置換候補の独立実測](../independent_p01_003_replacement_evidence.md)

## 独立 S09

023 の変更表89件、依存拡張21件、ABI 37件を各歴史 SHA の Git tree に再照合し、不一致は0件。変更表は G01 11件・common 69件・影響サンプル5件・移管追跡4件。Gate 指示71件と Operator 7件の過去の照合も適用した。現行との契約差分は G01/P01 の 06・Gate 07・正式09（AMD-E11-G01-P01-003）。ABI 37件のソース差分は jcs.py のみ。テスト差分は修正専用回帰1ファイル。候補と Owner 274 収録 HEAD の source/test・Schema を含む tree と lock は一致し、Gate 07 は S10・置換候補・現行 HEAD で同一だった。 [Owner 173](../../../../00_enhance_background/Revised_requirements_definition_documents/combined_review/173_20261122_dec_precode01_owner_gate_scoped_s09_s10_s11.md) · [正式09](../../../../10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P01-003_Gate_Contract_Amendment.md) · [Test Item 001](../ENH-E11-G01_01__001_candidate_identity.md)

| 要求・設計から 06/07・ABI への経路 | 審査結果 |
| --- | --- |
| FR-201/203、NFR-029、IF 23_41/42、DD 30_61/62 → 07-01/02/04、Strict Study・ContentRef・JCS・Manifest | PASS。固定 wire、実 Schema、hash domain 分離、決定的な byte と SHA 契約。 |
| NFR-030/031、LDD 21_23/40、DD 30_62 → 07-05/06/07/11、Session・Publisher・Reader・Privacy | PASS。同一セッション・障害分類・安全な実 FS と byte readback、AMD-001–003 の Factory・abort・typed failure。 |
| FR-186/AR-028、DD 30_61 → 07-03、PAG/typed provenance | PASS。名前付き endpoint、因果参照、Local の Product version ID null。 |
| NFR-033/035、IF 23_41、DD 30_63 → 07-08–10、P1-M06 dispatcher・単一適格性・worker | PASS。B02/B04 の実 Python 3.12・3 CI・有効 API。Study seed は wire の記録値。固定 CI の fit 経路に RNG 注入はなく、T3 は生成 stream のみ使用する。 |
| FR-203、NFR-036 → 07-12、Local Policy・Product v2 | PASS。AMD-004、既存保護回帰、LightGBM 既存 FAIL、legacy TD OPEN、navigation 範囲外を照合。 |

**S09-JCS-01 は CLOSED。** 旧候補は precision=6 で `{"alpha":0.123456789}` を `{"alpha":0.123457}` に変更した。修正経路は最短 round-trip 数字列と整数桁位置で書式を決める。置換候補は4種の Decimal 設定、flags/traps、RFC 16境界・tie、凍結7正例・7負例を通過し、期待 SHA-256 `55968803059efe675dcd30f924acdb2ab19a2cb9e6061cd18ed4feea0c2e9231` を維持した。実 ext4 で旧候補の bundle を制限 context から読戻し・再利用し、5ファイルの既存 byte を保持した。関連する common ABI の未解決指摘は0件。 [Test Item 005](../ENH-E11-G01_01__005_canonical_jcs.md) · [Test Item 007](../ENH-E11-G01_01__007_bundle_readback.md) · [RFC 8785 §3.2.2.3](https://www.rfc-editor.org/rfc/rfc8785.html#section-3.2.2.3)

## 独立 B05

Gaussian は生成係数行列の積と Schur complement、binary は因数分解と有理数の2×2行列式で再計算した。O/L の唯一の観測 CI は周辺 `X ⟂ Z`、M は `X ⟂ Z | M`。O/L の `Cov(X,Z | M)` は −3/7、−18/19。binary の全8セルに正の質量があり、残る観測対・条件集合は依存する。潜在 H を含む L については、Gaussian と binary 各24対・条件集合の分離規則との一致も既存独立実測で確認した。 [独立解析](preflight_analytic.json) · [置換候補の独立実測](../independent_p01_003_replacement_evidence.md)

| DGP | 生成と射影 | 参照 PAG |
| --- | --- | --- |
| O 観測 collider | Gaussian `M=2X+3Z+e`。binary `P(M=1｜X,Z)=.1+.4X+.4Z`。独立な根 X/Z。MAG `X→M←Z`。 | `X o→ M ←o Z` |
| L 潜在 collider | Gaussian `X=2H+eX, M=3H+3Z+eM`。binary `P(X=1｜H)=.1+.8H`、`P(M=1｜H,Z)=.1+.4H+.4Z`。独立な根 H/Z。潜在 fork を射影すると MAG `X↔M←Z`。 | `X o→ M ←o Z` |
| M mediator | Gaussian `M=2X+eM, Z=2M+eZ`。binary `P(M=1｜X)=.1+.8X`、`P(Z=1｜M)=.1+.8M`。MAG `X→M→Z`。 | `X o–o M o–o Z` |

外生 Gaussian 変数は独立標準正規。binary の根は独立 Bern(.5)、子は独立 uniform threshold。行は iid、観測列順 X/M/Z。O/L の非隣接対は空集合で分離されるので maximal。中央 collider の2矢印は不変。葉端点の TAIL/ARROW の4通りが同値で CIRCLE。M の鎖・逆向き鎖・fork は同じ非collider 類で、各 endpoint が変わり得るので4端点とも CIRCLE。O/L の PAG 一致は潜在構造の不可識別性と整合する。 [Ancestral Graph Markov Models](https://www.cmu.edu/dietrich/philosophy/docs/spirtes/annals2002.pdf) · [Markov Equivalence for Ancestral Graphs](https://arxiv.org/abs/0908.3605)

Gaussian に Fisher Z、binary に Pearson χ² と G² を適用する。M は条件付き CI を実質的に検査し、n=2048 は最小母集団期待数10.24と T2 の適格性に基づく。T2 の18セル再現と、正式9セルで recall 100/100、技術失敗0を確認した既存証拠を適用した。DGP-011 の不可識別性、実 FCI 空 graph、BK 過剰確定 hazard、非 null BK の FCI 前拒否、synthetic negative envelope を保持する。B05 の PASS は参照と科学評価範囲に適用する。Test Item 010 の定量合否は T3 完遂後に評価する。 [Test Item 010](../ENH-E11-G01_01__010_graph_a_reference.md) · [Test Item 011](../ENH-E11-G01_01__011_bk_latent_negatives.md)

## 最終 T3 事前登録

各セルは n=2048、R=6000、FCI alpha=.05、depth=max_path_length=−1、BK=null、bootstrap=0。9セル、54,000予定試行。33比較を Hard とする。

| セル | 分布 | Hard 比較 |
| --- | --- | --- |
| O-fisherz | Gaussian | EP、R、F、A |
| O-chisq | Binary | EP、R、F、A |
| O-gsq | Binary | EP、R、F、A |
| L-fisherz | Gaussian | EP、R、F、A |
| L-chisq | Binary | EP、R、F、A |
| L-gsq | Binary | EP、R、F、A |
| M-fisherz | Gaussian | EP、R、F |
| M-chisq | Binary | EP、R、F |
| M-gsq | Binary | EP、R、F |

EP はノード・隣接・名前付き endpoint が完全一致、R は真の2辺を回収、F は偽隣接ありまたは技術的失敗、A は M 側の真に強制された2 ARROW を保持。EP/R/A の下限は .80、F の上限は .10。EP は非空参照の完全 precision を含意する。A は中央 collider の存在を事前条件とし M で N/A。不適合分布・CI、選択・時系列・延期機能は N/A。Hard exact 契約は K の外に維持する。通常の precision、recall、FPR、完全 precision、exact skeleton/PAG、余分な TAIL/ARROW、CIRCLE 保持、理由別失敗と資源は report-only。全ノード独立は T2 診断。有効 PAG が空なら precision=0、F=0。技術的失敗・不適格・timeout は EP/R/A=0、F=1。通常 FPR と unsupported marks には評価可能な graph の分母を併記する。合否の F は予定全試行を分母とする。技術的失敗の偽成功、invalid graph などの契約違反は別記し、Gate PASS を妨げる。

片側 `alpha_j=.05/33`、z=`2.9646471260225313`。Wilson の対象側限界と exact binomial tail の両方で PASS。反対側限界が閾値を厳密に越えたとき FAIL、その他は INCONCLUSIVE。各 graph を1反復とし、辺や endpoint を独立標本に数えない。Bonferroni は binary データを共有する比較にも適用する。全33比較と exact 契約の充足が必要。全試行の完遂後に一度だけ集計し、途中の成績閲覧、optional stopping、追加・選別・再実行、セル除外・閾値緩和を禁止する。

| 指標 | PASS | FAIL | INCONCLUSIVE |
| --- | ---: | ---: | --- |
| EP、R、A | 4892以上 | 4708以下 | 4709–4891 |
| F | 531以下 | 669以上 | 532–668 |

設計仮定 EP=.90、R=.95、A=.90、F=.08。R=6000 の MCSE は順に .003873、.002814、.003873、.003502。設計 MCSE≦.005 と family 通過確率下界≧.90 を満たす最小 R は5723。R=6000 の下界は .929958471019、最も厳しい F 一比較の通過確率は .992217607891。非通過確率の和を使い、比較間の独立を仮定しない。PASS 境界の tail と直近の境界外を整数二項和でも照合した。 [解析記録](preflight_analytic.json)

正式 root は `2026120101`。キーは UTF-8 の `G01|T3-v1|2026120101|DGP|distribution|2048|replicate|data`、replicate は0–5999、distribution は G/D。SHA-256 を little-endian uint32 8語として SeedSequence → PCG64DXSM。生成器の4ベクトルと条件付き draw order を登録ソースで固定した。binary の χ²/G² は同じ DGP/replicate のデータを使う。Pilot root `2026112501` と `73000..73099`、preflight root `99107` は正式分母から独立。 [生成・参照・スコア](t3_protocol.py) · [正式登録 JSON](t3_registration.json)

## Runner と承認後の実行

検証済み production adapter/dispatcher が実際の cold FCI worker を試行ごとに起動し、synthetic in-memory sink を使う。名前付き edge、データ・stream・graph digest、失敗分類、適格性、各指標、CPU・wall・RSS と終了コードを1行ずつ flush/fsync する。隔離 cgroup v2 の `memory.max=1 GiB`、`memory.swap.max=0` をカーネルで制限し、scope 内全 PID の RSS 合計と個別 RSS、kernel memory peak、memory events を監視する。親子合計40 core-hours、42 wall-hours、単一 CPU affinity、並列1、回収余裕15秒、試行 timeout 15秒。上限到達または監視喪失は RESOURCE_BLOCKED。SIGINT/SIGTERM、timeout、上限では worker process group を停止し、subreaper で子孫を回収する。未完遂時は partial ledger を保持し、統計合否を出さない。 [Runner](t3_runner.py) · [production 呼出し](t3_product_attempt.py)

ランタイム、BLAS、lock、ABI、各ソースの SHA-256 は正式登録 JSON に固定した。正式実行時は別途 Owner 発行の記録に `T3_EXECUTION_AUTHORIZED` と `T3_REGISTRATION_SHA256=<登録JSONのSHA-256>` を独立した行で示す。Runner は承認記録、登録ハッシュ、cold ABI と実効環境を照合してから最初の正式データを生成する。

```bash
repo=/mnt/wsl/workspace/repositories/causal-atelier
review="$repo/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/30_test_report/G01/Trial01/t3_review"
candidate="$repo/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate"
out="$repo/_tmp_work/20261123_ENH_E11_working/G01_Trial01_T3_v1_formal"
sha256sum "$review/t3_registration.json"
systemd-run --user --scope --quiet \
  --property=MemoryMax=1073741824 --property=MemorySwapMax=0 \
  /usr/bin/env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  "$repo/.venv/bin/python" "$review/t3_runner.py" formal \
  --candidate "$candidate" --out "$out" --owner-approval "$owner_approval"
```

`owner_approval` は別途発行された Owner 実行承認記録のパス。Runner は出力ディレクトリを排他的に作成する。部分停止時も同じ campaign の記録を保持する。

G01 の正式定量判定と昇格は T3 実測待ち。Bridge は `UNFULFILLED / DEFERRED_TO_G10_P05`、legacy TD は OPEN、BK-positive と真正科学 negative 生成は延期を維持する。 [Gate 999](../ENH-E11-G01_01__999_gate_decision.md)

## 非正式 preflight の実測・参照元

提出版で root 99107 の9件を cold path で実行し、有効 PAG 9件を取得した。合成 timeout 1件と実適格性拒否 1件を加えた11件は全 ID が一意。timeout の grandchild も回収した。binary 各対のデータ SHA は一致した。wrong-circle、wrong-mediator、空 PAG、重複・invalid、完全・部分 ledger、分母、exact 境界の独立対照も通過した。CPU・wall・RSS の合成上限停止と SIGTERM は各 exit 2、停止された子は exit −9、既存の partial ledger を保持した。 [11件の ledger](preflight_attempts.jsonl) · [preflight 集計](preflight_summary.json) · [停止対照](preflight_resource_controls.json)

提出版 cold 9件の平均は CPU 2.577秒・wall 2.607秒。54,000件に直すと約 **38.65 core-hours・39.11 wall-hours**。最大観測値を全件に当てはめると 43.33 / 43.75時間で承認 cap を越える。少数測定の外挿であり、完遂は負荷・実行速度に依存する。cap は拡張せず、到達時は RESOURCE_BLOCKED とする。実測ピークは PID RSS 合計 401.4 MiB、単一 PID 211.4 MiB、cgroup 課金 244.8 MiB。過去の cold 36件は CPU 60.67秒・wall 60.76秒であり、正式予算の判断には提出版の追加監視・分離コストを含む。 [preflight 集計](preflight_summary.json)

023 は既存ファイルを直接参照する。

- SHA-256 `406d8881f59997ab85a024756cabc44f613ea727a45ed9dc3cf89b293e996dcd`。 [023_G01_Trial01_S09_B05_T3_evidence.md](../../../../../../../../../_tmp_work/20261123_ENH_E11_working/023_G01_Trial01_S09_B05_T3_evidence.md)
- SHA-256 `99169fd23e795e09fcef12f29d0f707fde3380caccb32f7f1205d132476fa80b`。 [023_G01_Trial01_S09_inventory.json](../../../../../../../../../_tmp_work/20261123_ENH_E11_working/023_G01_Trial01_S09_inventory.json)
- SHA-256 `68b38433dd2f31caade1a8c32a7405c924c9509822212e6a7f4ebeb7b7ec324a`。 [023_G01_Trial01_independent_S09_B05_T3_preregistration.md](../../../../../../../../../_tmp_work/20261123_ENH_E11_working/023_G01_Trial01_independent_S09_B05_T3_preregistration.md)

正式登録 JSON の SHA-256 は `7ee3fe702680710bc0e2569f1e302a342762bed695dbfb033f4e577e27dfbb9f`。 [正式登録 JSON](t3_registration.json)

### 非正式確認コマンド

以下の通常 preflight は exit 0、制御対照は各 exit 2。上記の repo、review、candidate を使用した。`preflight` には未作成の証跡ディレクトリの接頭辞を指定する。

```bash
preflight=/tmp/e11-g01-t3-review-274-final
t3_smoke() {
  systemd-run --user --scope --quiet \
    --property=MemoryMax=1073741824 --property=MemorySwapMax=0 \
    /usr/bin/env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    "$repo/.venv/bin/python" "$review/t3_runner.py" smoke --candidate "$candidate" "$@"
}
for mode in cpu wall ram signal; do
  t3_smoke --out "$preflight-$mode" --control "$mode"
done
t3_smoke --out "$preflight-smoke"
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 \
  "$repo/.venv/bin/python" "$review/t3_review_checks.py"
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 \
  "$repo/.venv/bin/python" "$review/t3_review_checks.py" "$preflight-smoke"
```

承認なしと否認記録を入力した引数ガードは、それぞれ exit 2 で停止し、出力ディレクトリも作られなかった。

## 2026-11-30 実行承認追補

Owner の実行承認を記録した。承認枠は CPU **48 core-hours**・wall **50時間**、実行対象登録 SHA-256 は `014d105d3e5f76a9902feaa8ac4b0a138acd4ad3c89adedf8f852152a35fba9a`。上の承認待ち記述と実行例は審査提出時点の履歴。正式起動には今回の runbook を適用する。 [Owner 実行承認](owner_t3_execution_authorization_20261130.md) · [承認前登録](t3_registration_pre_authorization.json) · [ローカル実行手順](t3_execution_runbook_20261130.md)
