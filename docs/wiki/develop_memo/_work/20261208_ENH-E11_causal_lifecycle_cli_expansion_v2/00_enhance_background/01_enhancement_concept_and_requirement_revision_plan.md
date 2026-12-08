# ENH-E11 Enhance構想・要件改定計画

> Document class: Planning / Decision Artifact
> Status: 再構成draft — 旧採用方針の初期統合。S03の条文/Scope全件照合とArchitecture差分確認前。新RunのFreeze/Authorizationではない。

## 1. Problem statement
Ariadneの既存因果分析基盤はGraph、識別、推定、診断の能力を持つが、Phase 1〜3で要求された潜在交絡下の探索、識別、異質効果、時間依存・準実験等の科学機能、方法別適格性と永続的再現証拠に不足がある。既存能力を重複実装せず、社内データサイエンティストが科学的に妥当な分析をLocal CLIから実行・再現できる範囲を拡張する。

## 2. Why now
E5〜E10後の基盤を活用し、2026-11-16 DEC09で採用されたPhase 1〜3のScopeを実現する。旧G01は実装完了候補まで達したが独立定量検証が未完。issue26-v1で上位契約と実行認可・詳細設計裁量・独立証拠を分離してG01から再計画する。旧Runのコード/判定を現Runの成果としない。

## 3. Current-state problem
基準はrelease a87334ba9736a2e039bdcb47f4b3ca476da1f7f5。Archiveの旧実装は別tree。現行能力の再利用・品質強化・新規開発・延期を区別する。旧調査のFoundation Gapの現況は基準差分で再確認する。旧G01の契約欠落・JCS数値context依存・FCI科学適格性・回帰分類の経験を再計画に利用する。

## 4. Target outcome
- UC01 潜在交絡下の探索とPAGの不確定性保持
- UC02 観察研究の識別・非識別と適格性
- UC03 平均効果とRefutation/Sensitivity/Diagnostics
- UC04 異質効果と支援対象の検討
- UC05 時系列lagを持つ探索
- UC06 施策の時間差・介入時点の効果
- UC07 cutoff近傍の局所効果
- UC08 Instrumentによる介入効果
- UC09 合成対照による反事実
- UC10 再現・監査

科学的負結果と技術失敗を識別し、識別仮定を満たさない場合は誤った成功を返さない。受入は実際の科学的保証と独立証拠による。

## 5. Scope
### In scope
Scientific Core、Local CLI、versioned Study/Graph/Method/Result、durable local file artifacts、manifest/hash/lineage、科学的適格性と独立検証。旧68 Scope/41 Method/10 UCの採用方針を保持する。Method一覧（科学的保証範囲の詳細はRD再構成で確定）:

| Phase | Method IDs and scope |
|---|---|
| P1 20 | M01 native randomized identification; M02 native backdoor identification; M03 DoWhy backdoor; M04 DoWhy frontdoor; M05 DoWhy IV B0 identification; M06 FCI; M07限定線形単一mediator frontdoor two-stage regression; M08 diff-in-means; M09 OLS; M10 IPW; M11 AIPW; M12 placebo treatment; M13 data subset; M14 random common cause; M15 bootstrap refutation; M16 adjustment-set sensitivity; M17 propensity-clipping sensitivity; M18 observed NCE; M19 observed NCO; M20 OLS partial R²/point RV(q=1) |
| P2 8 | M01 LinearDML; M02 CausalForestDML; M03 DRLearner; M04 ForestDRLearner; M05 S-Learner; M06 T-Learner; M07 X-Learner; M08 DRIV conditional IV structural slope |
| P3 13 | M01 PCMCI; M02 PCMCI+; M03 LPCMCI; M04 DiD 2×2 ATT; M05 Event Study; M06 ITS; M07 sharp RDD; M08 fuzzy RDD; M09 Wald B0 complier LATE; M10 B0 2SLS; M11 B1-A linear IV structural coefficient; M12 SCM point-only; M13 Synthetic DiD |

ATE/ATT/CATE/LATE/IV構造係数、局所効果を区別する。B0/B1の弱IV推論は採用済みAR反転信頼集合（集合形状を有限単一区間に限定しない）。NCE/NCOは明示的に指定できる研究に限る。既存Product v2は保護する。

### Out of scope
新規Web UI/API/Worker/DB統合、Phase4 policy/monitoring/drift、外販/顧客納入機構、未承認Methodと科学的variant、P3-M04 STAGGEREDの実行、一般化識別器や汎用Mediation等の延期範囲。外販は未決定でNFR-034はDEFERRED、RETIREDではない。旧Product Gapを新CLIのPASSで自動閉鎖しない。

## 6. Requirement changes expected
Method別科学的意味・適格性、typed negative、再現性、optional依存と互換性、atomic publish・verifying Reader、Privacyを実効FR/NFR/ARへ展開する。Study opt-in一つによるG05 row export、policy_ref除去、Method schema factoring、後続Gateの証拠再利用は旧S02採用方針を反映。個票はdefault禁止、G01ではrow export不可。公開Schema/ACと内部実装形状を区別。旧G01の後発17 AMDの技術的意味は要件/設計/07へ必要範囲で統合する。

## 7. Design changes expected
Scientific Core/DomainとLocal Application orchestration、Backend adapter、local persistenceの責務を分離し、外部library objectを公開wireへ漏らさない。Local Graphはcontent hashと科学的provenanceを使用、Product GraphVersionのDB Writerを転用しない。versioned strict wire、JCS/semanticとfile digestの分離、no-clobber atomic publishとreadback、fail-closed dispatch。重要Architecture/公開APIは上位契約、内部Class・Private Method・局所データ構造はCoding Agent A/Bに委譲する。

## 8. Risk / migration / compatibility
旧Product v2/既存科学・予測能力を保護し、Python3.12 Linux、optional backendの分離と実効依存lockを維持。外部BackendのAPI/科学的意味は実測し、非適格入力・missing backendを暗黙fallbackしない。ローカルprivate FS/非root owner・0700/0600、symlink/path安全、row minimizationを保持。同一UID/root等からの保護を約束しない。DEFERRED_PRODUCT_POLICY_BRIDGEとlegacy dependency guard TDの閉鎖条件を追跡する。旧T3 C案は科学的閾値変更を含むため新07で独立検討し、旧部分試行の合算禁止。

## 9. Architecture-review applicability
- Required: YES
- Reason: Local runtime entrypoint、ownership、persistence/Schema/lineage、既存Productとの共存を変更する。
- Method: 旧Architecture/ADR/stockと新baselineを差分照合し、重要な責務・依存方向・公開契約を確定。未変更の妥当な決定を再審議しない。内部設計を事前freezeしない。

## 10. Proposed Gate decomposition
旧Gateを仮のsemantic claim mapとする。G01 Local context/FCI PAG、G02 Identification、G03 average effect/refutation/sensitivity、G04 CATE/HTE、G05 HTE diagnostics/privacy artifacts、G06 temporal graph、G07 DiD/Event/ITS、G08 RD/IV/LATE、G09 SCM/SDID、G10 cross-Method replay/compatibility/science closure。S04でDAGと各Gate受入後に依存可能な保証を評価し、境界変更の必要性を判断する。実装量だけではGateを増やさない。

## 11. Approval required before implementation
既承認の意味を維持する範囲の文書再構成に逐次承認を求めない。重要な新規選択/変更はOwner決定を記録し、G01の上位契約、06/必要Pxx/07、独立Oracleとprotected scopeを確立後、exact target commitのFreezeと実行grantをOwnerが明示し05へ記録する。旧RunのS10/S11/999は有効化しない。科学実行は固定Candidate・事前登録・個別grantを要する。

## Provenance
[旧01](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/01_enhancement_concept_and_requirement_revision_plan.md) / [旧02](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/02_enhancement_concept_approval_record.md) / [旧Method scope](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/10_requirements_definition/10_32_scientific_method_scope.md) / [旧S02](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/137_20261122_dec_s02_eight_simplifications_owner_approval.md) / [P3-M04](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/167_20261122_dec_s09_p3m04_owner_a_propagation_audit.md) / [Issue #13](https://github.com/kousuke-ota-datascience/causal-atelier/issues/13)
