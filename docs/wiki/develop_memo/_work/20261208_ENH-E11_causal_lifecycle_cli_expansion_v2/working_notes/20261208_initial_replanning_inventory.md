# ENH-E11 v2 — 初期再計画・既存成果物再利用評価

2026-12-08 JST / Planning working note (非normative、承認・実行認可ではない)

## 1. Instance identity and baseline

- Project: Ariadne
- Enhancement: ENH-E11 / E11
- Run ID: ENH-E11-20261208-v2
- Repository: kousuke-ota-datascience/causal-atelier
- Branch: feature/ariadne_mvp_e11_v2
- Remote name: origin (Operator環境で実在を確認する)
- Work root: docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2
- Workflow: issue26-v1
- Release SHA / planning baseline: a87334ba9736a2e039bdcb47f4b3ca476da1f7f5
- Historical archive SHA: b19f685d8f464a06dadbc2afd976c108b491bc38
- Historical fixed candidate: ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96
- Issue #26 CLOSED、Issue #13 OPEN。旧G01 BLOCKED_INCOMPLETE / PROMOTION_NOT_ALLOWED。旧grant, candidate, 999は引継がない。
- Feature/PrototypeはRelease SHAに一致し、Archive HEADも指定SHAに一致。baseとarchiveのsrc/tests/pyproject.toml tree/blobが異なる。旧G01製品コードを新Runへコピーしない。旧work rootはbaseにも存在するため、新rootを分離し、旧rootは変更しない。

## 2. Initial inventory and disposition

Git tree再帰取得（非truncated）: 00=655, 10=91, 20=18, 30=41 files。00配下RD=22, LDD=17, BD=18, IF=261, DD=27, combined_review=230。これらは物理ファイル数であり、全件技術審査完了ではない。

| Source | Initial disposition | Action |
|---|---|---|
| 00_01〜00_04 | REUSE | scope/既存能力の調査入力。baseline差分のみ再確認 |
| 01/02 | RESTRUCTURE | 68 scope, 41 Method, 10 UC, DEC09および後続Owner判断を保持し、新Run実行認可から分離 |
| 03/04 | RESTRUCTURE / REVISE | 後発簡素化とAMDを統合した要件/設計delta |
| 05 | REVISE | 有効な要求→設計→Gate→AC、依存・互換性 |
| RD/LDD/BD/IF | REUSE / REVISE | 既存ストックの粒度を原則維持。公開契約と内部設計を識別し最新Owner決定・Schemaと照合 |
| DD | REUSE / RESTRUCTURE | Component別A/B入力、内部Class/Private methodを委譲。保護すべき上位契約を明示 |
| 旧06/Pxx | RESTRUCTURE / REVISE | 実装意味を新形式の自己完結contractに統合。内部Howの過剰固定を除去 |
| 旧07/Oracle | REVISE | 独立期待値・科学意味・正負例を再評価、新Runの受入契約と保護closureを作る |
| 旧09/80/combined_review | ARCHIVE | 17件の09（P01=3/P02=3/P03=1/P04=4/P05=4/ACCEPTANCE=1/T3=1）を現行意味と承認証拠に照合。過去の09/80自体は移植しない |
| 旧20/30/999 | ARCHIVE | 失敗機構、fixture、検証方法、回帰知識を抽出。新Candidateの証拠にしない |
| 旧40 | RECREATE | issue26-v1のactive manifest＋新identity |

注意: 09の正確な内訳は P01 3 + P02 3 + P03 1 + P04 4 + P05 4 + ACCEPTANCE 1 + T3 1 = 17。旧文書の古いheader状態だけで承認有無を判断しない。

## 3. Historical G01 lessons

- P01: manifest evidence欠落、Graph-negative reason、JCS数値のcaller Decimal context依存を解消する契約・検証を保持候補にする。S09-JCS-01は旧候補で再現、置換候補で独立対照・readbackにより閉鎖。
- P02: PrivacyDecisionのresource/authority binding、値同値性、typed negative diagnostics。P03: strict GraphProvenance、PAG endpoint、親source/hash、Reader互換。公開意味と内部実装形状を分離。
- P04: FCI CI eligibility、カテゴリsupport、Fisher-Z数値適格性、非null BK拒否、Product v2 Policy bridge延期。科学的適格性を内部Howとして自由化しない。
- P05: Manifest Factory dependency inversion、prepublication abort、session binding、CLI error分類。内部Port設計はA/B候補、atomicity/privacy/CLI意味は保護。
- 旧Completion: 274 passed / 2 deselected / 11 warnings。独立999: Items 001–009,011–013 PASS、010 BLOCKED。追補S09/B05 PASS、正式T3はsignal 15で中断、4,633/54,000 attempts、BLOCKED_INCOMPLETE。科学的FAILやPASSを意味しない。
- 既存LightGBM依存guardのbaseline FAILとNavigation影響外の区別を新baselineで再評価。TD-G01-LEGACY-DEPENDENCY-GUARD-01、DEFERRED_PRODUCT_POLICY_BRIDGEを黙示閉鎖しない。
- T3 C案はOwner policy adopted、formal 09 review/freeze pending。9セル×500=4,500、EP≥.80、F≤.15、R/A report-only、IUT one-sided .05 all 18 hard comparisons。旧v1から科学的要求の変更がある。新07策定時に独立レビューと科学的妥当性、旧v1 exposure/campaign scope、固定seed/分母/停止/予算を確立。旧部分試行は新Run分母に含めない。Warm/batch/persistent/parallelの自動採用なし。

Provenance:
- [旧02](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/02_enhancement_concept_approval_record.md)
- [旧06](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/06_Ariadne_ENH-E11_G01_implementation_instruction.md)
- [旧07](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/07_Ariadne_ENH-E11_G01_test_instruction.md)
- [旧Completion](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/20_implementation_reports/G01/Trial01/E11-G01_01__implementation_completion.md)
- [旧999](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/30_test_report/G01/Trial01/ENH-E11-G01_01__999_gate_decision.md)
- [T3 formal decision](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/30_test_report/G01/Trial01/t3_review/t3_formal_independent_decision.md)
- [T3 C policy](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-T3-001_Gate_Contract_Amendment.md)

## 4. Replanning sequence (not new gates)

S01 初期棚卸し済み。個別条文の有効性/後発決定の照合はS03で実施。
S02 active manifest 84 filesからconditional 31を除いた83 filesを新rootに配置。固定identityを8 prompt/guide filesへmaterialize。旧authorityなし。GitHub connector上で正本materializerの文字列置換とassignment検査相当を実施、Python CLIは未実行。Freeze前に実checkoutで公式scriptの同一出力・remote名・pathsを確認する。authoring skeletonsは未完成。
S03 上位契約: 旧02 DEC09, 129/131/134/137/156/167/177 等後発判断と17 AMDを有効RD/LDD/BD/IFへ照合。特にG01共通公開契約を具体化し、旧DDをA/B用へ分離。製品Scope/科学意味を変更する場合のみOwnerへ。Architecture reviewは必要（entrypoint、persistence、schema、ownership変更）だが旧レビューを差分利用する。
S04 旧G01–G10 semantic claim・依存を再評価。G01 foundation+FCI一体の妥当性、独立受入可能な境界を検討。Work Packageは実行単位。後続Gate詳細06/07の全件完成をG01開始条件としない。
S05 G01 06/07/required Pxx、独立Oracle、protected/candidate/checkpoint/guarantee pathsとclosure。実装依存の科学計算実測は実行phaseへ。
S06 上位契約・Gate契約・独立ACの意味整合性、入力/保護/委譲・実行準備を確認。
S07 Owner actual decision on exact target SHA and grant, new 05. Freeze+grantは一つのOwner決定で明示可。S08は認可後のみ。

## 5. Open matters (not automatic blockers to S03)

- 旧v1の停止記録はあるが、実験結果のOwner/Author exposure、ローカルledger保全は未確認。T3の新しい推論scope確定前に解消する。C案の実効契約化は自動で行わない。
- 旧Scopeの後発内部利用・row export・nonessential requirement簡素化と現baseline正本の差分。
- G01のsemantic boundary、Package構成、科学的受入設計。
- 実checkoutでの公式materializer/環境の確認（Freeze前）。
- 未認可: 製品実装、科学計算、Gate acceptance、正本promotion。

本メモは作業記録であり、権限・進捗のruntime sourceではない。

## 6. S03 additional baseline comparison (2026-12-08)

Current product canonical `docs/wiki/requirement_definition/` at a87334ba9736a2e039bdcb47f4b3ca476da1f7f5 and archived pre-revision `Revised_requirements_definition_documents/_source_snapshots/` at b19f685d8f464a06dadbc2afd976c108b491bc38 have identical Git blob SHA for all six product documents:

| File | Git blob SHA (both) |
|---|---|
| 00_product_concept_memo.md | da8d10b1f1631893529a92c8a45373e55aa9f005 |
| 10_requirements_definition.md | 40b83f29c67b4a39f6db5393be7534c5e892d656 |
| 21_logical_data_design.md | 72903b9ad48b5b7edabaa7bb1c2cace42aa46ce7 |
| 22_product_basic_design.md | 87196f2f03a7f3367724bc05fb254d1a4d98109e |
| 23_api_interface_design.md | 131467f02222f105a49e6dfdbcec0f49cadb0f41 |
| 30_detailed_design.md | 04d83541e55ab0364500afb4b92ef55c10785a0c |

READMEも同一blob。したがって正本変更に伴う全面再ベースラインは不要。旧改訂版の既存粒度を活用し、最新意味への差分照合を優先する。ただしsource/testsの一致、旧改訂の正しさ、承認の有効性はこの比較から推論しない。

旧03/04には後発判断により無効となった提案・記載（顧客SI納入前提、Combined必須、旧Product GraphVersionを用いる設計など）が残る。単純コピーせず、旧03/04の科学・設計知識と最新stock/承認を照合する。旧01/02の再構成draftはcommit 9526c02516b2c6cda198013bce4b87e8ad45e151。次に03/04/05とG01関連stock、公開Schema、17 AMDの意味・承認範囲を再構成し、詳細設計の候補と保護対象を切り分ける。IFの261ファイルのうち240はschema_drafts配下。全てが新Runの実効公開契約ではない。

Instance生成の公式Python CLIによる検証は未実行。GitHub上の実行可能権限とOwner Linux環境へのアクセスは同一ではない。現段階では文書authoringを妨げないが、Freezeまでに実環境の確認を要する。Remote Name=originは暫定運用設定。
