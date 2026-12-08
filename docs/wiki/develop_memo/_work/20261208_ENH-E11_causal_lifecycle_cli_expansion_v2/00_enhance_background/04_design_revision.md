# ENH-E11 設計改定案

Document class: Planning / Decision Artifact
Status: RECONSTRUCTED_DRAFT / ARCHITECTURE_DELTA_REVIEW_PENDING

## 1. Architecture delta

現行Product v2 CLI/API/Worker/DBとScientific Coreは保護する。新Local CLIは独立したversioned input/outputを用い、Product Navigation・Workspace・DB lifecycleを実行前提にしない。旧基準正本は同一で、旧Architecture方針を再利用する。新設Componentの責務・依存を以下のように確定候補とする。

| Component boundary | Responsibility / non-responsibility |
|---|---|
| Scientific Domain / shared Kernel | 科学的意味・型・不変条件・純粋計算。外部backend型、CLI、DB、Webに依存しない |
| Scientific ports/adapters | Method適格性・実効availability、Backend呼出・raw出力正規化。Optional importは当該Methodだけ。科学target再定義や公開policyの重複なし |
| Local Application | validated Study/Contextの実行順序、preflight・eligibility・publication orchestration。具体CLI/FS Adapter、Product WorkerやNavigationを直接操作しない |
| CLI composition / Interface | versioned config/args dispatch、trusted context作成、依存のcomposition、exit/stdout/stderrの公開意味。科学アルゴリズムや最終保存権威を持たない |
| Local artifact / publication adapter | TrustedRoot相対key、実bytes/hash、stage/validate/no-clobber atomic publish、indeterminate/abort、Reader。科学的真値・Method選択を決めない |
| Existing Product | 既存GraphVersion/DB/Result/CLI/API/Worker authority。Localに暗黙移行しない |

依存方向: CLI → Local Application → Domain/ports。Adapter implements port。Domain/Applicationから具体CLI/Backend/DBへの逆依存なし。既存Scientific Kernelの再利用を優先。Productの新機能統合なし。

## 2. 公開契約・科学的意味（保護候補）

- versioned Local v1 Study、Graph、Status、Effect Result、Manifest、Commit MarkerとOperation別artifact inventory。G01 DISCOVERはEffect Resultなし。既存v2の5 CLI入口・Result/manifest・operation matrixを維持。新入口 ariadne-causal-local = ariadne.interfaces.cli.local_causal.command:main。既存5入口の名称/target分類を固定し、必要な旧分類testの変更は限定・独立期待値保護。
- Schema structural validationとcross-file/semantic validationを分離。ContentRefの5 fields（identity, relative_key, sha256, media_type, schema_version）、実bytes/hash、Study JCS request hash、Graph semantic digest、Artifact bytes、Manifest bytesを混同しない。Manifest descriptor 6 wire fields（key/sha256/size_bytes/media_type/privacy_class/visibility）、入力・生成Graphのlineage join、status/manifest/run/operation/methodの一致。Pure factoryは物理証拠を捏造しない。実Readerが物理joinを検証。
- P1-M06専用Question/Design/Config profileでstrict dispatch。公開GraphProvenanceのrequired keys method_id/backend/ci_test/assumptions/source_refs/parent_graph_ref、source_refs question/design/dataset。Graph source refsはexact validated Study refs。旧G01名のprofileはdispatchしない。
- G01 typed negative envelopeは予約reason SCI_NO_ADMISSIBLE_PAG singleton、diagnostics.jsonのexact run_id/operation/method_id/reason_codes、Statusとの値一致。技術失敗と混同禁止。真正producer延期。Graph-positiveはdiagnostics/Effectを捏造しない。
- Manifest/Marker seal前にlive trusted root/UID・same request/staged inventoryとPolicyの再評価。許可valueは構造同値、発行者署名/object identityを要件にしない。Abortは同一attempt/sessionにのみ効き、他attemptや公開済みrunへ作用しない。post-rename不定はfalse COMPLETE禁止。
- 科学的適格性と数値契約は03 §3およびMethod固有契約を保持。B0/B1/DRIV/非IV CATE/局所効果、AR集合を混同しない。独立Oracleと閾値はCodingの権限外。
- FCI pinned Backend候補 causal-learn 0.1.4.8の実効API/version/CIを確認し、BK=nullのみ。単一Local pure policy、Product v2 bridgeはG10独立受入まで未完了。

## 3. Coding Agentへの委譲境界

下記は設計責務の境界であり実行grantではない。既存設計が適用できるComponentではB案を用い、必要なら内部設計を改訂。適用できなければA案。06/Pxxに対象sourceとDD input/outputを明示する。

| Component | 既存DD input（候補） | Protected WHAT | Delegated HOW |
|---|---|---|---|
| Local codecs / spec / manifest | 30_60,30_62 | strict public wire, RFC8785, digest projection, joins, fail-closed | parser/DTO/private factory構成、数値表現実装 |
| ContentRef / publish / Reader / privacy | 30_60,30_62 | root containment、actual bytes、same-run Policy re-evaluation、atomicity、same-attempt abort |内部型・Port分割・session capabilityの具体実現、局所refactor |
| Graph / provenance | 30_61 | wire/version、PAG/lag、source-parent identity、immutability、hash/Reader互換 | 内部Graph representation、private validators |
| FCI/Method capability | 30_61,30_63 | 全CI適格性、科学意味、registry single authority、typed errors、Backend constraints | 安全な計算/キャッシュ/内部class構成、同値なpreflight効率化（未完了を許さない） |
| Local Application / CLI | 30_60,30_62 | layer dependency、public entry/exit/stdout、real publication lifecycle、旧ABI | 内部Port/Factory/constructor/injection、composition |
| 後続Method | 30_61,30_63他 | Estimand・公開output・適格性・科学制約、passed-Gate guarantee | Gate別に委譲scopeとDD更新先を設定 |

具体的な旧Private Class.Method/Factory/Session Tokenの形状を新Runで自動freezeしない。既存Product呼出面や複数Packageが依存するInterfaceを変更する場合は、変更閉包・互換性・他Packageの契約を確認する。上位契約を変える変更はOwner判断。独立期待値/Oracle/閾値は変更不可。詳細設計の実装との同期はCoding完了時の責務。

## 4. Persistence, migration, compatibility

Local private ext4/XFS同一FS、非root EUID/owner、0700/0600、trusted dirfd/no-follow/relative path、no-clobber、Readerで実効意味を保証する。Product DB migrationなし。Same UID/rootを隔離できると主張しない。G05 Study単一opt-inのみ。Method profileのstructural共通化は意味の完全性/positive-negative parityを要する。Python3.12 Linux・optional profile、実効lock/API/実測。Combined環境/JS runtimeを一律必須としないが独立golden期待値を維持。

## 5. Transition Debt

- DEFERRED_PRODUCT_POLICY_BRIDGE: G10で単一pure policyへの既存Product consumer接続、実際のdelegationと回帰/影響閉包で閉鎖。G01ではLocal policyのみ。
- TD-G01-LEGACY-DEPENDENCY-GUARD-01: baseline FAILを新baselineで再現・影響分類。新Runでは旧OPENを閉鎖済みにしない。
- BK-positiveおよび真正SCI_NO_ADMISSIBLE_PAG producerは別Enhancementへ延期し、G10の完了と混同しない。
- Product Local統合は後続Enhancement。顧客納入は未決定。

## 6. Architecture review and remaining work

runtime entrypoint、ownership、persistence/schema/lineageに変更があるためconditional review必須。旧Architecture資料、現baseline source、重要Component境界と契約を差分確認する。現時点はAuthorの設計候補であり独立受入・Owner freezeではない。後続Gate固有詳細実装と実環境は各Gateに割当。05で矛盾・残件を明示しS04に接続する。

Provenance: [旧04](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/04_design_revision.md), [旧23_41](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/23_api_interface_design/23_41_cli_scientific_ports.md), [旧23_42](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/23_api_interface_design/23_42_local_result_manifest_artifact.md), [旧DD](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/30_detailed_design/30_62_local_execution_publication.md).
