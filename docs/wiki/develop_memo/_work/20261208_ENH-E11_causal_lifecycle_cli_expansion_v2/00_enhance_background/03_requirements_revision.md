# ENH-E11 要件定義改定案

Document class: Planning / Decision Artifact
Status: RECONSTRUCTED_DRAFT / EFFECTIVE_SNAPSHOT_PENDING (Run ENH-E11-20261208-v2)

## 1. 基準と変更目的

製品正本 (release a87334ba9736a2e039bdcb47f4b3ca476da1f7f5) と旧改訂前snapshotは6文書すべて同一blob。旧採用済み意味と後発判断を維持し、社内Local Scientific CLIの41 Method/68 Scope/10 UCを実現する。既存製品の要件・状態を根拠なく変更しない。正式採番済み旧改訂候補FR/NFR/ARを再利用し、新IDを不要に作らない。ここでのBeforeは製品正本、Afterは新Run候補であり実装済みではない。

## 2. Requirement delta

| 対象 | Before | After / 保持する意味 |
|---|---|---|
| FR-185〜187, AR-028/029 | 既存Question/Design/Graph・Native識別 | Local content refs/hash、FCI/PAG等価類・未確定端点、Method/Estimand/Design/Graphに対する識別と適格性を分離。非識別を自動点推定許可にしない |
| FR-188, AR-030 | Frontdoor数値推定未提供 | FD-A限定線形単一Mediatorの識別と数値ATEを別判定 |
| FR-189〜192, AR-031〜033/044 | 既存推定・診断/Refutation | 既存再利用、Random Common Cause/Bootstrap等拡張、NCE/NCOは適格な明示指定のみ、古典OLS partial R²/point RV(q=1)限定、IPW/AIPWの重み/推論/overlap/balance/ESSを区別 |
| FR-193〜195, AR-034/035 | 非IV CATE/IV異質効果の第一級契約なし | 7非IV CATE手法とDRIV構造係数を別target。Exploratory点推定とConfirmatory推論、pointwiseとsimultaneousを区別。個票は適格性・単一Study opt-in・最小化 |
| FR-196, AR-036 | 時系列因果探索契約なし | PCMCI/PCMCI+/LPCMCI、lag/同時点/潜在交絡と適格性を保持 |
| FR-197, AR-037 | 時点準実験契約なし | DiD初期2×2 ATTのみ、STAGGEREDはDEFERRED・型付き実行拒否、Event StudyとITSは別Method/estimand/inference |
| FR-198〜199, AR-038〜040 | RD/IV/LATEと弱IV集合未提供 | Sharp/Fuzzy局所効果、B0二値Z/A無調整complier LATE、B1指定C加法線形IV構造係数。AR反転集合の有界/非有界/非連結/全実数、非退化just-IDでEMPTY不可、退化境界は数理的EMPTY/未定義/失敗を区別 |
| FR-200, AR-041 | SCM/SDID未提供 | Donor fit/汚染/期間・対象効果、SCM初期point-only |
| FR-201〜203, AR-042/043 | v2 CLI/ResultとProduct GraphVersion | versioned Local CLI、型付き科学負結果/技術失敗、点推定/uncertainty/scienceを別軸。Local Graph content hash/immutable source-parent provenance。既存Product DB version不変更 |
| NFR-029/033 | 既存再現性・依存条件 | strict canonical identity、入力/実効版/seed/split/hash/manifest、機能別検証済み環境 |
| NFR-030/031 | 保存と権限 | no-clobber atomic publish、partial/indeterminate区別、TrustedRoot/UIDと実inventory再検証、個票default拒否 |
| NFR-032/036 | 既存依存・互換性 | optional backend不足を当該Methodに局所化、旧Product v2/CLI/科学・予測契約保護 |
| NFR-034 | 顧客配布方針未確定 | MUST/DEFERRED/UNVERIFIED/FUTURE。現在の内部CLI実装・受入条件ではない |
| NFR-035, AR-044 | 既存科学品質 | 41 Method独立既知真値・負例・推論品質・事前登録。G10再利用は新Run内の独立受入と不変closureの立証時のみ |

個別条文の候補は [RD](Revised_requirements_definition_documents/10_requirements_definition/) に格納する。上表のID範囲は関連領域を示し、各条文の一対一before/after全件照合は05で行う。

## 3. G01/commonの保持すべき科学・機能不変条件

- G01の実行Methodは P1-M06 / DISCOVER / GRAPH_STRUCTURE。strict e11 Local v1 wire、Question/Design/Datasetの実bytes/hash、Graph/Identification inputはnull。旧v2を暗黙変換しない。
- PAG endpoint・node名・Graph content hashとfull-file digestを区別。Local version_id/parent_version_id=null、typed provenanceのMethod/Backend/CI/assumptionsと正確な3 source refs、standalone parent_graph_ref=null。
- FCIはfisherz/chisq/gsqの適格性をBackend前に判定。全X/Y/Sを対象（depthに依存しない）。カテゴリは宣言整数domainを維持、全層の期待セル数≥5、浮動小数/未宣言/縮退を拒否。Fisher-Zはfull-sample float64 correlation、n>|S|+3、Cholesky、kappa2×eps≤1e-6、両側inverse残差行和∞norm≤1e-8、有限かつ|partial r|<1。未完了/数値不確かはfail-closed、FCI呼出なし。これは既採用AMDの科学的意味であり、実装アルゴリズムの自由化によって緩和しない。
- G01 BK=nullのみ実行。非null BKはBackend semantics未検証/exit4で前置拒否、漏洩/fallback/正常publishなし。BK-positiveは別future enhancement。SCI_NO_ADMISSIBLE_PAGは予約reason。真正科学producer/proofは別future enhancement。synthetic envelopeを科学実績にしない。空または不確定な有効PAGはpositive。
- JCS RFC8785 canonical bytes/hashはcaller Decimal context非依存、duplicate/nonfinite/不正値拒否、distinct digest domains。入力hashは実FD bytesから検証。
- Publication成功は同一run/hash/TrustedRoot/UID/inventoryに対する再検証とno-clobber、実readback成立後のみ。Privacy許可はprivate immutable valueの構造同値を許し、callerのallow booleanや署名を権威としない。Publisherの独立Policy再評価が必要。G01 aggregate-only。
- G05 row outputは単一Study opt-in（別flag・署名なし）、policy_ref削除。nonroot private ext4/XFS root、0700/0600、source/Method/allowlist/schema/resource caps、許可前row iterator=0、漏洩禁止。same UID/rootは信頼境界内。
- Local Methodの単一pure policyと既存Product v2の実際の挙動を保持。BridgeはG10で実装・独立受入、G01からの呼出・旧Product修正は禁止。

## 4. 削除・延期・科学的受入

既存Product要件を廃止しない。旧E11未公開の署名/二重opt-in/policy_ref・不必要な運用機構は既採用判断に従い実装対象から除外。外販・Phase4・新規Web統合・未採用MethodはScope外。NFR-034とSTAGGEREDはDEFERREDでRETIREDでない。

DEC-E11-V2-G01-01 (2026-12-08 JST) により新Run G01限定C policyをOwner採用。9×500、EP≥.80、F≤.15、18 hard comparisonのIUT、R/Aはreport-only。旧FWER同時比較保証と同一ではない。C案は他Methodへ自動適用せず、正式受入設計は07に反映し、独立検証では旧結果exposureの未確認状態とcampaign単位の推論scopeを明示する。新Runについての条件付きIUT誤受入制御のみを主張し、過去との通算保証は主張しない。旧部分試行は新Run証拠にしない。採用済みの科学的意味・exact契約は維持する。

## 5. 残件

旧改訂候補の全条文・Schema・Methodごとの正確な対応、現sourceとの整合性、Architectureの重要境界、Gate配分とACを05/04およびS04/S05で確認する。後続Methodの実測をG01起動前の一律前提にしない。新RunのC方針のみ採用済み。上位Snapshot/Freeze/grantなし。

Provenance: [旧03](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/03_requirements_revision.md), [旧S02](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/137_20261122_dec_s02_eight_simplifications_owner_approval.md), [旧AMD scope](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-ACCEPTANCE-001_Gate_Contract_Amendment.md), [T3](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-T3-001_Gate_Contract_Amendment.md).
