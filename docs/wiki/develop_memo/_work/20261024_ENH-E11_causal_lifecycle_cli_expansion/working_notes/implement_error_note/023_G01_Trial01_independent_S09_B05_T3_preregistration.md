# ENH-E11 G01 Trial 01 独立 S09・B05 審査と T3 事前登録案

**S09 は指摘あり・受入保留。B05 は数理参照を検証済み・正式受入保留。T3 は承認待ち・正式実行未着手。** 固定候補の共通 JCS に、同じ入力でも実行コンテキストでバイト列と digest が変わる反例を再現した。科学面では、観測・潜在 collider の Gaussian／二値 SCM と PAG を独立に検算し、mediator と全ノード独立を追加対照にした。T3 の推奨案は **9セル、K=33、各6,000反復、計54,000 fit**。この文書は事前登録の審議案であり、G01_999 の記録と `PROMOTION_NOT_ALLOWED` は現行のまま扱う。 [既存999](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/30_test_report/G01/Trial01/ENH-E11-G01_01__999_gate_decision.md) · [実行証跡](023_G01_Trial01_S09_B05_T3_evidence.md)

## 審査対象と根拠

| 対象 | 固定値 |
| --- | --- |
| Repository / branch | `kousuke-ota-datascience/causal-atelier` / `feature/ariadne_mvp_e11` |
| 審査時 HEAD | `2e56c2a04f4d11d10fdcb7b3ad5c148ab6747d91` |
| Fixed Trial Candidate | `72bcd6acaab6caf48827bf2bb6cd5e249afd658b` |
| 実装 S10 / 限定 S11 | `307404e01c43bb83a286986f8f6d124e53032509` / `7c15920ab46c46b3a084432736c2c32fbb087e92` |
| 改訂受入凍結 / Gate 07 blob | `211f8b75245b849c2a4b2c057d656ef191df4d28` / `aec107e27c8a17e550b96c25b6b1a2ab6eabc38a` |
| 既存独立検証の履歴 | `f7d881597a7543b21df4751f466572b38c1cda34` と上記 HEAD |

Owner 173 の Gate 単位審査、177 の G01 事後検証、271 の受入凍結を順に適用。固定候補との source/test/Schema/lock の一致、計768 path を確認して、主ツリーで候補と同じ科学コードを実行した。実装 S10/S11 は来歴、改訂 Gate 07 は受入の根拠。Bridge は G10/P05 に移管し未完了のまま保持。G01 は BK=null、非 null BK 拒否、synthetic negative envelope が対象。BK-positive と実科学 negative 生成は延期。Temporal/他 Gate の実装・科学未確定は当該 Gate の審査対象。 [Owner 173](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/173_20261122_dec_precode01_owner_gate_scoped_s09_s10_s11.md) · [Owner 177](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/177_20261123_dec_g01_exec01_owner_adopted_evidence_rephasing.md) · [Owner 271](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/271_20261124_g01_acceptance_001_owner_freeze.md) · [正式 AMD](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-ACCEPTANCE-001_Gate_Contract_Amendment.md) · [改訂 Gate 07](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/07_Ariadne_ENH-E11_G01_test_instruction.md)

## 独立 S09 審査

draft8 の全402件を歴史 SHA と改訂受入 SHA で再照合した。G01 向け候補85件のうち OWN_GATE は11件中8件、COMMON_SHARED は69件中22件が改訂凍結点で変化。IMPACT_SAMPLE の5件は同一。Gate 指示71件、Operator 7件の現物は歴史索引にすべて存在。LDD 21_00/23/40/41、G01 の正式09群、JCS vector と strict diagnostics を追加し、変更された実装・テスト・設定37 path と直接の Port/Reader/FCI 依存を照合した。G10 の変更4件は Bridge の移管を追跡。他Gate 317件の意味的審査は対象外。 [draft8](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/s09_g01_scoped_review_inventory_draft8.json) · [SHA・影響範囲一覧](023_G01_Trial01_S09_inventory.json)

| 要求から ABI への経路 | 審査結果 |
| --- | --- |
| FR-201/203、NFR-029、P01/07-01/04 → 23_41/42、30_11/60 → decoder、ContentRef、JCS、ManifestFactory | Strict decode、Study/Graph/Manifest の hash domain 分離、既存 wire 互換の証跡を確認。**JCS の実行コンテキスト依存を再現**。 |
| NFR-030/031、LDD 21_23/40、IF 23_41/42、DD 30_62、P02/P05/07-05/06/11 → セッション、Publisher、Reader、Privacy | 名目 session と独立保持 tuple、trusted root/EUID、同値 decision の再評価、FD/実 ext4 の atomic・Reader 追補と整合。AMD-001–003 の Factory、abort 期間と typed failure の証拠を確認。 |
| FR-186/AR-028、P03/07-03 → GraphEvidence、typed provenance、Reader | cast せず endpoint を保持、Local の Product version ID は null、Question/Design/Dataset の参照は Reader が再確認。型契約と科学正答の判定を分離。 |
| 10_32 / NFR-033/035、IF 23_41・DD 30_63、P04/07-08–10 → P1-M06 registry、validated request、単一 eligibility、worker | 3 profile の厳格 dispatch、独立 B02/B04 の SHA 適用性、actual API/CI と non-null BK fail-closed を確認。P04 の「declared seed」を worker へ運ぶ実装は確認した。worker は fit に seed を適用しないため、対応 CI の fit は決定的処理として扱い、Study seed は記録値として扱う旨を明確化する余地がある。 |
| FR-203 / NFR-036、改訂07-12 → Product v2、Local policy、旧CLI | 既存268件と AMD-004 の証跡は同一候補へ適用可能。空 PAG 実 backend、実 Reader/equal decision、旧 CLI 分類を抜き出し **8件通過**。既存 LightGBM FAIL と TD OPEN、navigation 対象外を保持。 |

### S09-JCS-01 再現した共通 ABI 指摘

`{"alpha":0.123456789}` の JCS バイト列は通常の Python 3.12 環境で `{"alpha":0.123456789}`、`decimal.localcontext().prec=6` の下で `{"alpha":0.123457}`。同一入力の SHA-256 も `55968803…` → `8767723d…` に変わった。原因は `Decimal(repr(number)).normalize()` が呼出元の decimal context を参照すること。共通コーデックは Manifest、Study request hash と Reader の join に使われる。既存 golden vector の実測は既定コンテキストの結果として有効で、今回の ABI 反例を解消しない。07-04 と NFR-029 の決定性に対する未解決の指摘として Owner に提示する。候補の修正および正式 999 の更新は未実施。 [実装 jcs.py](../../src/ariadne/shared/serialization/jcs.py#L13) · [RFC 8785 §3.2.2.3](https://www.rfc-editor.org/rfc/rfc8785.html#section-3.2.2.3) · [再現結果](023_G01_Trial01_S09_B05_T3_evidence.md)

## 独立 B05 数理審査

### SCM と母集団 CI

表の誤差は独立な標準正規、二値の根は独立な Bernoulli(0.5)。二値ノードは表の確率に基づきノードごとの独立な Uniform 閾値で生成する。欠測・選択・時系列依存を含まない独立同分布標本を用いる。

| DGP | Gaussian（Fisher Z） | Binary（Pearson χ² / G²） |
| --- | --- | --- |
| O 観測 collider | X,Z は根。M=2X+3Z+ε | X,Z は根。P(M=1∣X,Z)=.1+.4X+.4Z |
| L 潜在 collider | H,Z は根。X=2H+εₓ、M=3H+3Z+εₘ | H,Z は根。P(X=1∣H)=.1+.8H、P(M=1∣H,Z)=.1+.4H+.4Z |
| M 観測 mediator | X は根。M=2X+εₘ、Z=2M+ε𝓏 | X は根。P(M=1∣X)=.1+.8X、P(Z=1∣M)=.1+.8M |

O/L とも唯一の測定変数対の CI は周辺 X⊥Z。Gaussian の X,Z の条件付き共分散は O が −3/7、L が −18/19。他の対とその単変数条件付き共分散は全て非零。二値では8セルがすべて正。周辺と各層の 2×2 行列式を有理数で検算し、M=0/1 の X,Z の非正規化行列式は O が −1/100、L が −1/125。潜在を含む full DAG も経路規則と全24の対・条件集合が、Gaussian の exact Schur complement と二値確率表の双方で一致した。M では X⊥Z∣M だけが成立。以上は指定係数における faithfulness の結果。 [数理・再現証跡](023_G01_Trial01_S09_B05_T3_evidence.md)

### MAG と PAG

O の MAG は X→M←Z。L では潜在 fork X←H→M が X↔M に射影され、Z→M を保持する。X,Z の唯一の道は M が collider のため周辺で閉じ、M 条件付きで開く。M から葉への祖先経路がないので bidirected の ancestral 条件も満たす。非隣接 X,Z は空集合で分離されるので maximal。

O/L とも同値類は skeleton X–M–Z と中央 collider を共有し、M 側には2本の ARROW が強制される。左右の葉で TAIL/ARROW を組み合わせた4種の ancestral completion が同じ m-separation を持つため、葉は CIRCLE。PAG は **X o→ M ←o Z**。O の生成器が観測 DAG でも、G01 の FCI 評価では潜在を排除する事前知識を与えない。M の非collider class では X→M→Z、逆向きの鎖、M を共通原因とする fork が同値で、各端点に複数の mark が可能。参照は **X o–o M o–o Z**。 [Richardson–Spirtes の ancestral graph 原著](https://www.cmu.edu/dietrich/philosophy/docs/spirtes/annals2002.pdf) · [Ali–Richardson–Spirtes の MAG 同値性](https://arxiv.org/abs/0908.3605)

### 適用範囲と反例

- O/M は DGP-021 の collider/mediator の具体化。L は記録176が候補とした多変量・非時系列の拡張で、DGP-011 の時系列過程の代用を承認した記録は確認できない。二値 O/L/M も CI方式を実質検証するための具体化案。数理参照は確認済みで、Gate 全体の B05 受入は DGP と評価セルの Owner 確定を要する。 [GRAPH-A 採用記録](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/working_notes/20261116_sr04_dec04_graph_oracle_graph_a_owner_decision.md) · [記録176](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/176_20261122_g01_p1_m06_graph_a_independent_oracle_candidate_cases.md) · [Test Item 010](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/30_test_report/G01/Trial01/ENH-E11-G01_01__010_graph_a_reference.md)
- 二変数の潜在共通原因 X=H+εₓ、Y=H+εᵧ と、直接モデル X=√2U、Y=U/√2+√1.5V は同じ二変数 Gaussian 分布。潜在存在や bidirected edge を観測のみから必須の正答にできない。BK hazard では完全 skeleton で禁止 Y→Z を満たす DAG（Z→Q→Y、Z→Y）と MAG（Q→Z、Q→Y、Z↔Y）がともに観測 CI を持たない。Z 側 TAIL は強制されない。011 の pinned 0.1.4.8 は孤立 BK orientation 対照で TAIL 固定と追加 stdout を観測し、G01 CLI は実 fit 前に非 null BK を拒否した。 [Test Item 011](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/30_test_report/G01/Trial01/ENH-E11-G01_01__011_bk_latent_negatives.md) · [既存追補](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/30_test_report/G01/Trial01/independent_acceptance_001_supplement.md)
- Fisher Z の Gaussian 結果を χ²/G² に転用せず、両者に exact 二値 CI と支持度を与えた。単一 collider は周辺独立だけで欠辺を見つけられるため、条件付き CI でしか欠辺を除去できない M を追加した。深さ0では Gaussian M の X–Z が各 n で100/100残った。深さ−1では改善。二値 M の n=512 は M 条件付き独立表の最小期待度数が母集団で 2.56（n=2048 では10.24）で、T2 でも512では各100/100が typed 不適格。深さ−1と n=2048 はこの結果から提案する固定候補。これら3点 graph は高次条件集合や discriminating-path/selection の包括検証まで主張できない。 [実行証跡](023_G01_Trial01_S09_B05_T3_evidence.md)

## DEC07 補足 T2 Pilot

alpha=.05、BK=null、depth=max_path_length=−1。O/L/M×3 CI×n=512/2048 の18セル各100反復で、候補の eligibility/dispatch と worker の fit を同一プロセスで計測。chisq/gsq は各 DGP/n で同一データを使用した。別の全ノード独立対照 n=2048 各100反復で any-edge は Fisher Z 8/100、χ² 9/100、G² 9/100。これは graph 単位の指標であり、単一 CI の nominal α や下表の唯一の真の欠辺に対する FPR と区別する。費用測定用に cold worker を9セル×4回実行し、全36回で結果を得た。 [実行証跡](023_G01_Trial01_S09_B05_T3_evidence.md)

| n=2048、各100反復 | Fisher Z | χ² | G² |
| --- | --- | --- | --- |
| O の exact PAG / 誤隣接 graph | 96 / 4 | 94 / 6 | 94 / 6 |
| L の exact PAG / 誤隣接 graph | 93 / 7 | 95 / 5 | 95 / 5 |
| M の exact PAG / 誤隣接 graph | 96 / 4 | 94 / 6 | 94 / 6 |

上記9セルで typed failure 0、完全 recall 100/100。O/L の全強制 arrowhead の一致数は表の exact PAG 一致数と同数だった。n=512 の結果（不適格分を含む）、計時、データ digest は実測証跡に保存した。事前に導出した参照を使った探索結果で、T3 分母には入れない。 [DEC07](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/working_notes/20261116_sr04_dec07_quant_mc_compute_budget_owner_decision_proposal.md)

## T3 事前登録案（承認待ち）

### セルと合否指標

**推奨 K=33。** O/L/M × `fisherz/chisq/gsq` の9セル。Fisher Z は Gaussian、χ²/G² は binary。各セル `n=2048, R=6000, alpha=.05, depth=-1, max_path_length=-1, BK=null`。Scope と判定値を承認し、DGP/Reference/runner の hash を固定してから一度だけ正式に実行する。

| 区分 | 指標・閾値 | 比較数 |
| --- | --- | ---: |
| Hard exact（T0 / 契約） | 固定参照との形式・endpoint、JCS/hash、readback、typed negatives、既存回帰は完全一致・誤許可0。技術的失敗の偽科学成功は即時の契約違反。 | Kに含めない |
| Hard stochastic 全9セル | 片側 Wilson 下限 `P(precision=1) ≥ .80` と `P(recall=1) ≥ .80`、上限 `P(誤隣接あり、または技術失敗) ≤ .10`。空予測の precision=0。 | 27 |
| Hard stochastic O/L、承認条件 | 真に強制された M 側の2 ARROW が両方正しい graph の確率の下限 ≥ .80。数値は新規の G01 向け提案。欠辺・失敗は0。 | 6 |
| Conditional / N/A | M の compelled-arrowhead 率は真の強制端点がないので N/A。対応しない分布×CI、選択／時系列、延期の BK-positive・実科学 negative は N/A。適用条件は登録時に固定し、run 中の不適格は失敗分母に残す。 | 0 |
| Report-only | 各 replicate の実 precision/recall/FPR の平均と MCSE、exact PAG、余分な TAIL/ARROW、CIRCLE 保持、elapsed/RSS、理由別 failure。全ノード独立の any-edge は補足 T2 診断。 | 0 |

P(precision=1)、P(recall=1) を平均 precision/recall の保守的な下界に採用する。Bernoulli 化の単位は独立 DGP replicate 1件で、同一 graph 内の辺・端点は独立試行として数えない。選んだ3点参照には真の欠辺が1本だけある。異なる比較や離散CI間でデータを共有しても、Bonferroni を Gate-wide に適用する。 [DEC07](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/working_notes/20261116_sr04_dec07_quant_mc_compute_budget_owner_decision_proposal.md) · [Morris・White・Crowther の ADEMP 原著](https://doi.org/10.1002/sim.8086)

### R と多重性

Bonferroni 片側 `α_j=.05/33≈.00151515`。Wilson の対応方向の限界を使い、同じ方向の exact binomial p-value ≤ α_j も PASS 条件とする案。後者は Wilson 近似に加え、有限反復での family-wise false acceptance を保守的に制御する。反対方向の Wilson bound が閾値を完全に越えれば FAIL、それ以外は INCONCLUSIVE。INCONCLUSIVE が1件でも残れば受入保留。表示丸めによる判定変更なし。

設計仮定は perfect precision=.90、complete recall=.95、全強制端点 hit=.90、誤隣接／失敗=.08。これは Pilot を参考に設定した計画値。design MCSE≤.005 に必要な最大 R は3,600。各比較の exact binomial 通過確率から `1 − Σ_j P(比較 j が通過しない)` を計算し、family 通過確率下界≥.90 を満たす最小の整数 R は **5,723**。固定 R=6,000 では下界 **.929958**、最も厳しい比較の通過確率 **.992218**。design MCSE は perfect precision／端点で .003873、recall .002814、誤隣接／失敗 .003502。p=.5 での一様最悪 MCSE は .006455。実効成績が設計値より閾値に近い場合は通過確率が下がる。R=6,000 の exact-guard 付き計数は、下限比較 **4,892以上**、誤隣接／失敗 **531以下**。計算コード・感度表を添付した。 [R 計算証跡](023_G01_Trial01_S09_B05_T3_evidence.md)

### RNG・完遂・停止

- 正式 root seed 候補は `2026120101`。T2 root `2026112501` と分離。UTF-8 の `G01|T3-v1|2026120101|DGP|distribution|n|replicate|role` を SHA-256、32-bit little-endian 8語の SeedSequence から PCG64DXSM。replicate は `0..5999`、生成 role は `data`。χ²/G² で同一生成 stream を共有し、Method 固有の RNG が必要になった場合は CI名を含む `fit` role を分離して事前凍結する。対応する固定 CI の fit は決定的で worker への有効な RNG 注入は観測されなかった。方法・版・stream hash・seed manifest を登録に含める。
- run 前に Reference/DGP/runner/lock/ABI を照合。各 replicate ID につき結果または timeout・入力不適格・backend/output validation 失敗を1行保存。各失敗は precision/recall/endpoint の 0 と FPR 対照の 1 に算入。空の有効 PAG は失敗コード扱いせず、予測空としてスコアする。R_planned、attempted、eligible、valid PAG、failure、timeout と原因を全件保存。
- 固定 R を完遂後に一度だけ集計。途中で性能値を見て追加・削減・再起動採用、閾値緩和、セル除外は不可。1反復15秒の監視 timeout は失敗1件。global cap 超過、同一 campaign の続行不能、identity 不一致は `RESOURCE_BLOCKED` または前提違反として partial ledger を保持し、その campaign を合格にしない。明確な契約違反は直ちに記録する。

### 実測資源と予算案

Linux WSL2 ext4、i5-1235U、Python 3.12.16、NumPy 2.2.6、causal-learn 0.1.4.8、BLAS/OMP 1 thread。cold production worker、validated adapter、synthetic in-memory sink の範囲を正式 T3 品質確認経路として提案する。既存の実 CLI/FS/Reader は独立の機械受入証拠。cold 36試行の総 CPU 60.67秒・wall 60.76秒。各セルの p50/p95 を添付し、その最大 p95 は CPU 1.926秒、wall 1.927秒、最大観測 wall 1.972秒。親 peak 77,204 KiB と子 peak 220,824 KiB の合算目安は約291 MiB。少数の cold 試行の p95 とメモリ合算は上限保証ではない。

| 項目 | 提案 |
| --- | --- |
| R×セル | 6,000×9＝54,000 fit、内部 bootstrap 0 |
| 補足 T2 実費 | 深さ−1の18セル、全ノード独立対照、cold 計測の合計は約90.0 CPU秒・90.2 wall秒（各起動時の初回 probe、深さ0の感度対照、その他の検証を除く）。 |
| 見積り | 単一 worker で実測平均から CPU/Wall 約25.3時間、最大セル p95 から約28.9時間 |
| 承認予算案 | **40 core-h、42 wall-h、並列1、peak RSS cap 1 GiB/job、合計 RAM 1 GiB**。固定費・I/O・環境揺れの余裕を含む。 |
| 対照 | in-process 計測は fit 内訳と分散の Pilot として使用。正式予算は cold product path から積算。並列化時は環境・RSS・throughput を再計測してから登録を確定する。 |

### Owner 判断

1. **S09-JCS-01** — 共通 codec の実行コンテキスト非依存を保証する修正を別作業として認可し、hash domain、旧 bundle readback、既存 regression への影響を確認する案を推奨。代案はサポート対象とする context 境界を明示した受入契約の変更で、同一値に対する既存の決定性の扱いを再審議する必要がある。現時点の候補と凍結文書は保全。
2. **B05 / T3 の対象** — DGP-021 の Gaussian 具体化、L の非時系列拡張、二値具体化と M 対照を承認し、**K=33** で collider の強制 endpoint にも明示的に下限を置く案を推奨。同じ9セルで endpoint を報告軸に置く **K=27** 案も事前決裁可能。K=27・R=6,000 の設計下界は .938358。CIRCLE の保持を確率的な合否にも含める場合は、登録前に既存の6比較を exact PAG の比較へ置換する案、または比較を追加して K/R を再計算する案を審議する。いずれも既承認の DGP-011 時系列範囲を変更せず、潜在不可識別性の負例を保持。
3. **R / 資源** — 6,000×9 の単一 worker 予算案を承認するか、同一候補・同一 R で並列実測後の別予算を承認する。コスト上限に収まらなければ `RESOURCE_BLOCKED` として、承認前の計画を再審議する。
4. **独立受入** — この審査は実装 Author の結論を証拠とせず再導出した。一方、同じ担当が既存010の追補にも関与しているため、参照・候補セルの最終承認には別 Reviewer の確認を推奨する。正式 S09 指摘の処置と B05 の範囲承認、T3 登録・予算承認を記録してから正式実行に進む。
