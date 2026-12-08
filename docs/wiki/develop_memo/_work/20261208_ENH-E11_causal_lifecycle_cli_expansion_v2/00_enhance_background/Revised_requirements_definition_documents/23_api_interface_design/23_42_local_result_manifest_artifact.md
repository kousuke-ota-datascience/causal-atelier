# 23_42_local_result_manifest_artifact

> **New Run authoring status:** 旧公開wire/Bundleの再利用候補。外部観測可能なartifactとcross-file意味・atomicityを維持。内部Class/Factory実現方式は[04](../../04_design_revision.md)の委譲範囲で変更可。旧承認記述は新Run認可でない。

## 1. 公開される契約と責務

Local runのFile BundleはProduct DBのResult/Artifact/Lineage Resourceと異なる永続化Interfaceであり、同じ科学的Resultの意味を共有する。ファイルの作成者・参照者は検証済みsame-UID、non-delegated OS Principalとprivate TrustedRootの範囲で責務を持つ。共有・委譲主体を無条件には許さない。ProductのProjectMembership OWNER/EDITOR/VIEWERを、DB未接続のFile Interfaceへ擬似適用しない。

公開ディレクトリは `ROOT/runs/{run_id}/` の一単位で不変とする。Readerは `manifest.json` と `_COMMITTED.json` を検証して初めてbundleを受け付け、個々のArtifactの存在だけを成功と解釈しない。公開Manifestは科学的結果の内容、Artifactは物理bytes、statusは実行事実を表す別権威である。

## 2. Local file layout（相対キー）

~~~text
ROOT/
  .staging/
    {random-staging-token}/
       study.json
       status.json
       result.json                  # Effect Operation時のみ
       graph.json                  # graph operation時のみ
       diagnostics.json            # 対応Method時のみ
       row_effects.parquet         # 明示許可された時だけ
       manifest.json
       _COMMITTED.json
  runs/
    {run_id}/                      # 同一Filesystem内で一括rename公開
       study.json
       status.json
       result.json                  # Effect Operation時のみ
       ... 
       manifest.json
       _COMMITTED.json
~~~

- `run_id`は安全な固定文法（ASCII英数、`-`、`_`、最大128文字、`.`・`..`・path separator禁止）を満たす。run IDはGraph/Question/Content IDを代用しない。
- Artifact keyはbundle rootからの相対POSIX path。絶対path、`..`、空component、prefix混同、symlink、hardlinkによるroot外参照を拒否する。Path validation後もOpen時のO_NOFOLLOW／dirfd相当の操作でraceを防ぐ。
- `.staging`は完成bundleでない。staging rootとfinal rootの同一デバイス／同一FileSystem／atomic directory rename可能性をpreflightで確認する。NFS/object-store/Windows/異FSで同等性を前提化しない。
- 同じ `run_id` の再実行は既存Manifest/request hashが一致し、readbackも成功する場合のみその結果を参照できる。異なるhashは `RUN_ID_CONFLICT`。上書き禁止。

### 2.1. Operation別Bundleとcross-schema不変条件

`manifest.schema_dispatch.result`はEffect Resultを判別するだけであり、IDENTIFYや診断の結果を代替しない。OperationごとにManifest/Status/Artifact inventory/Method/上流hashを連結して検証する。

| Operation | 正常な必須Artifact | 条件・禁止項目 |
|---|---|---|
| DISCOVER | `study.json`、`status.json`、Graph生成成功なら`graph.json` | 科学的なGraph無し負結果では`diagnostics.json`とnonempty reasonが必須。Graph無しは`schema_dispatch.graph=null`。いずれも`result.json`は禁止 |
| IDENTIFY | `study.json`、`status.json`、`identification.json` | 識別Proof、Graph/Design/Estimandと上流hashを検証。非識別もtyped negativeとして保持。Effect Resultは禁止 |
| ESTIMATE | `study.json`、`status.json`、`result.json` | `schema_dispatch.result=e11-local-effect-result/1`。Point不在はnull+reason。Estimator未呼出のnegativeを架空の推定値に置換しない |
| REFUTE / SENSITIVITY / DIAGNOSE | `study.json`、`status.json`、`diagnostics.json` | Method別診断のtyped result、上流Effect/Graph/Design hash、seed、適用条件を検証。Effectを再発行しない |

**G01 DISCOVERのlineage参照意味:** `Study.inputs.graph=null`は入力Graph不使用を意味する。一方、`Manifest.lineage.graph`はGraph-positive時に**生成された出力 `graph.json` のContentRef**を表し、Graph-negative時はnull。`lineage.identification=null`。Graph-positiveでは出力Refの`relative_key`はTrustedRoot起点の`runs/{run_id}/graph.json`、Descriptorの`key`はbundle root起点の`graph.json`とし、prefix写像後のkeyと`sha256/media_type`が一致し、Graph-negativeではG01に限り閉じた理由コードSCI_NO_ADMISSIBLE_PAGをStatusにただ1個要求し、diagnostics.jsonを必須とする。P01で文字列のみの技術失敗偽装を拒否し、P04/P05は科学的に検証された原因なしに負結果を発行しない。Statusの汎用公開Schemaは変更せず、G01のsemantic validatorで制約する。Manifest Artifact Descriptor自体には`upstream_ref`を追加しない。P01はStudy入力Ref↔Manifest lineage値、出力Graph Ref↔Inventory Descriptorの純粋な値の等号を検証し、P02/P05/Readerは実ファイルbytesと上流Source/Graph/Statusの意味的joinを再照合する。このG01注記は他OperationのGraph入出力契約を変更しない。

全Operationで`manifest.json`と`_COMMITTED.json`が必要で、どちらもartifact inventory外に置く。Inventoryは実在するstudy/status/Graph/Identification/Effect/Diagnosticsと対応するbytes hash、size、MediaType、Privacyを全件列挙する。各Operation/Method固有の内部JSON profileをstrictに検証し、Method profile未登録を実行許可としない。内部profileは5種類の公開payload versionを増やさない。

DISCOVER成功時はGraphが必須。科学的に正当なGraph無しnegativeを技術的Backend失敗と区別し、後者を成功Bundleに変換しない。その他OperationのMethod-specific profileは当該Method提供前に厳格化してpositive/negative fixturesを検証する。

## 3. Result JSON

本節のEffect ResultはEffectを生むOperationにだけ適用する。`DISCOVER/IDENTIFY`ではダミーEffectを生成せず、Manifestの`schema_dispatch.result=null`とOperation別ValidatorでGraph/Identification成果物を検証する。

| Key | JSON type | Mandatory | Meaning |
|---|---|---|---|
| `schema_version` | string | YES | `e11-local-effect-result/1` |
| `result_id` | string | YES | immutable result identity |
| `run_id` | string | YES | Local run identity |
| `estimand` | object | YES | family、population、contrast、time、target reference |
| `design_ref` / `question_ref` | object | YES | content identity、hash |
| `graph_ref` | object/null | conditional | graph evidence、kind、version、hash |
| `identification` | object | YES | status、proof reference、reasons、lineage |
| `point` | object | YES | availability、value（number/null）、unit、reason |
| `uncertainty` | object | YES | availability、kind、level、CI/AR set、reason |
| `science_acceptance` | object | YES | evidence state、evidence ref/null |
| `diagnostics` | array | YES | method-specific typed refs、warnings |
| `method` | object | YES | Method ID、effective estimator/backend/inference config |
| `privacy` | object | YES | classification、row-level capability、release policy |

数値 `point.value`がない場合は `point.availability != AVAILABLE` かつ理由必須。`point.value`が存在しても `science_acceptance.state=PASS` を導けない。未知・未実測のScienceは `NOT_EVALUATED`。Result中に生データ、Python object、非有限JSON number、絶対入力path、secret、credentialsを埋め込まない。

例：

~~~json
{
  "schema_version": "e11-local-effect-result/1",
  "result_id": "example-effect",
  "run_id": "example-run",
  "estimand": {
    "family": "LATE_COMPLIER",
    "population": "compliers",
    "contrast": "A1-A0"
  },
  "design_ref": {
    "identity": "design-1",
    "relative_key": "inputs/design.json",
    "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
    "media_type": "application/json",
    "schema_version": null
  },
  "question_ref": {
    "identity": "question-1",
    "relative_key": "inputs/question.json",
    "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
    "media_type": "application/json",
    "schema_version": null
  },
  "graph_ref": null,
  "identification": {
    "status": "IDENTIFIED",
    "proof_ref": {
      "identity": "proof-1",
      "relative_key": "upstream/identification.json",
      "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
      "media_type": "application/json",
      "schema_version": null
    },
    "reasons": []
  },
  "point": {
    "availability": "AVAILABLE",
    "value": 0.5,
    "unit": "outcome",
    "reason": null
  },
  "uncertainty": {
    "availability": "NOT_REQUESTED",
    "kind": null,
    "interval": null,
    "confidence_set": null,
    "reason": {
      "code": "NOT_REQUESTED_BY_USER"
    }
  },
  "science_acceptance": {
    "state": "NOT_EVALUATED",
    "evidence_ref": null
  },
  "diagnostics": [],
  "method": {
    "id": "P3-M09",
    "backend": "native",
    "config": {},
    "inference_method": null,
    "backend_version": null
  },
  "privacy": {
    "classification": "AGGREGATE",
    "row_level_export": false
  }
}
~~~

上記の`sha256`は64桁0で**Schema上は形式妥当だが、実bytes由来の検証済みdigestではない**。実行入力として受け付けない。例は説明用であり、MethodとEstimand/識別の科学的適格性を証明しない。Schemaと実効Hash/Methodの受入条件は別に検証する。

## 4. AR Confidence Setの損失ない表現

B0/B1でAR検定反転により得る信頼集合は、全ての実数を含む場合も、非連結や非有界の場合も単一区間とは限らない。Finite CI schemaへの丸め込み禁止。これはStatistical confidence setであり、Partial Identificationの識別集合とは異なる（その区別は科学的推論契約に属する）。

~~~json
{
  "confidence_level": 0.95,
  "topology": "DISCONNECTED",
  "components": [
    {
      "lower": {"kind": "NEG_INFINITY"},
      "upper": {"kind": "FINITE", "value": -2.0},
      "lower_closed": false,
      "upper_closed": true
    },
    {
      "lower": {"kind": "FINITE", "value": 3.0},
      "upper": {"kind": "POS_INFINITY"},
      "lower_closed": true,
      "upper_closed": false
    }
  ],
  "inversion_evidence": {"identity": "ar-grid-and-brackets", "relative_key": "artifacts/ar-grid.json", "sha256": "0000000000000000000000000000000000000000000000000000000000000000", "media_type": "application/json", "schema_version": null}
}
~~~

- 上例はAR集合のサブオブジェクトであり、外側の`uncertainty.kind=AR_CONFIDENCE_SET`に配置する。`inversion_evidence`は必須ContentRef。ゼロdigestは実測でないダミーであり実行時には拒否する。
- 各endpointは `FINITE(value) / NEG_INFINITY / POS_INFINITY` のtagged union。JSONに `NaN / Infinity / -Infinity` numberを含めない。
- Componentは下界昇順・空でないintervalで、重複・接続する成分は数学的に和集合として正規化する。真のdisconnectedは成分数2以上。有限・無限端点のclosed flagは規定値に一致すること。
- `topology` は **`EMPTY / ALL_REAL / DISCONNECTED / UNBOUNDED / BOUNDED`**。優先順位はEMPTY（`components=[]`）→ALL_REAL→DISCONNECTED→UNBOUNDED→BOUNDEDとし、DISCONNECTEDには非有界componentが混在し得る。全実数は `topology=ALL_REAL; components=[(-∞,+∞)]` の一意表現。**数学的EMPTYは汎用Codecで正常な推論結果として表現可能**。B0/B1のjust-identified MethodでEMPTYが科学的不整合ならMethod-specific validatorで拒否し、計算`FAILED`と混同しない。
- 推論がUNAVAILABLE/FAILEDならconfidence_set=nullとreasonが必須。単なる `point_only` から合格区間を捏造しない。Monte Carlo coverageと弱IV頑健性はMethod別の独立科学検証で評価する。
- Intervalの端点条件やstrict inequalityの扱い、AR statistic/covariance/threshold/reference・数値探索精度は30_61/30_63のMethod別検証契約に属する。

## 5. Graph／temporal evidenceの往復

Graph JSONは `e11-local-graph/1`。現行Local CLIで生成・消費するGraphは`version_id=null`かつ`parent_version_id=null`とし、いずれかがnon-nullなら未対応Product importとして拒否する。架空Product IDを発行せず、既存Product GraphVersionの所有者・既存契約を変更しない。Graph自身のimmutable identityは`content_hash`と外部ContentRefにより識別し、頂点ID、graph kind（DAG/CPDAG/PAG/temporal variants）、endpoint pairs（tail/arrow/circle）、lag・time index policy、assumptionとsource reference/hashを損失なく保持する。GraphEvidenceはimmutable科学Valueであり、方向改訂は元Graphを不変に保った別のLocal科学Versionと再識別を要する。将来Product importを追加する場合は明示別契約と検証済みProduct provenanceが必要である。

禁止する可逆でない変換：
- PAG circle-circle、circle-arrow、bidirected等をDAG単一向きへ丸める。
- 不確定な同時点edgeを確定時系列方向とみなす。
- lagと時刻の正負規約を失う。
- Graph FIXEDを「因果モデル科学的真」とみなす。
- 未確定GraphからのIdentificationをWARN overrideで勝手に点推定へ許す。

## 6. Manifest／Commit marker

`manifest.json` の最小必須項目：

| Group | 必須情報 |
|---|---|
| identity | `manifest_version=e11-local-manifest/1`、run_id、operation、request_hash、schema dispatch |
| lineage | question/design/graph/dataset/upstream Identification refs＋hash、effective Estimand |
| execution | technical/result science axis、actual backend and method、inference config、analysis mode |
| runtime | repo commit/dirty、Python/platform/CPU/BLAS threads、uv.lock hash、installed distribution/version、extras、actual API probes、**canonical_codec_version** |
| stochastic | effective seed、stream derivation、split/partition hash、fold、Bootstrap config、retries |
| artifacts | canonical relative key、type、size bytes、sha256、privacy classification、visibility |
| review | method Reference／Science evidence refs（未実行ならnull）。顧客配布の法務判断はManifest外で管理 |

`_COMMITTED.json` は `{"marker_version":"e11-commit/1","run_id":"...","manifest_sha256":"...","request_hash":"..."}`。Manifestは自身のhashを含めず、markerがManifestのbytes hashを指す。Markerはartifact一覧の外側にあり循環hash参照を作らない。Readerは marker→Manifest→各Artifact hash/size/MediaType→Operation別必須/禁止Artifact、schema_dispatch、Status、Method、upstream lineage cross-refを検証する。外部からの上流参照もtrusted root＋hashの範囲で再照合する。

**Status/Manifestの型と実行事実:** `manifest.execution.technical_status`および`status.technical_status`は`COMPLETED/VALIDATION_FAILED/CAPABILITY_UNAVAILABLE/EXECUTION_FAILED/PUBLICATION_FAILED`の同一閉Enumであり、当該runについて値も一致しなければならない。成功公開済みrunの`COMPLETED`はMarker・Manifest・Inventory・Status・必要Artifactの独立Reader検証後に限る。各JSON Schemaの同一Enumは**単一ファイルの構造整合性**しか保証せず、別ファイル間の等号はOperation Bundle/Readerが検証する。すべての内部科学ContentRefについても公開E11 ContentRefと同じ安全な`relative_key`構文を要求するが、正規表現だけでFS内の実在・symlink/race・owner/mode・実bytes SHAを証明したとは扱わない。Readerのverified dirfd／同一FD／hash／privilege判定が引き続き必要である。

Manifestに全source pathを生の絶対パスで記録せず、再現に必要な参照とdigest、非機微な環境要約を格納する。内部CLIのManifestにはSBOM referenceや顧客配布承認状態を要求しない。個票Parquetをdefault summary／console／JSONに含めない。

### 6.1. Operation dispatch・Hashの非循環性

5つの採用済みVersion (`e11-local-study/1`, `e11-local-graph/1`, `e11-local-effect-result/1`, `e11-local-manifest/1`, `e11-local-status/1`) はstrictに判別し、Markerは独立`e11-commit/1`。Resultの不存在は非Effect Operationで`schema_dispatch.result=null`として表現し、Operation別validatorで必要/禁止の整合を検査する。

`request_hash = SHA256(JCS(validated typed Study JSON))`、Codecはstrict `e11-json-jcs-rfc8785/1`（Product `hash_mapping(default=str)`不使用）。Graph内部`content_hash`は自己fieldを除いた意味射影のSHA256、外部`ContentRef.sha256`はGraph File実bytesのSHA256。Manifestは自己hashを持たず、Markerの`manifest_sha256`は保存Manifest実bytes。run_id/request_hash/Method/Estimand/GraphVersion/Privacyと全upstream/file hashはcross-schema意味Validatorで突合する。

## 7. PublishとReadback failure semantics

1. Output root自体のowner/permissions、同一FS、run_id未使用、承認済みprivacy policyを確認。
2. `.staging/{token}`を権限 `0700`、各通常fileを `0600` で生成し、Method adapterの**すべての出力先**をstaging配下に限定する。
3. 各Artifactをhash、schema、row-level leakage、method-specific semantics検査。Manifest/markerを作成し、ファイル・ディレクトリをfsyncする。
4. Publication直前にstaging bundleの全件readbackとReference integrityを検証。失敗すれば公開せずrollback。
5. Linux同一FSの`renameat2(RENAME_NOREPLACE)` directory操作のみを可視化pointとして `runs/{run_id}` をpublish。親dir fsyncでdurabilityを補強。
6. Crash後のrecoveryは公開runのmarker検証を行い、未公開stagingは成功とせず隔離／管理者条件下のみ清掃する。rename直後の電源断時の耐久性はOS/FS保証範囲で判定。
7. Runはimmutable。rename後のfsync/readback不明は`PUBLICATION_INDETERMINATE`として既存runを削除・上書きせず、partial publicationをsuccess扱いしない。既存 `ArtifactStorePort.store/retrieve/exists/delete` ではこの複数fileトランザクションは保証しない。

出版のatomicityはディレクトリ単位のvisibilityであり、異Filesystemやネットワーク障害を越えるexactly-once保証ではない。Proofにはfault injectionとFS boundary testが必要。

## 8. Local privacy／distribution

- 個票を含む `row_effects.parquet` は `RESTRICTED_ROW_LEVEL`。通常出力では作らない。明示Studyの単一明示opt-in、非root実行UIDが所有するprivate ext4/XFS TrustedRoot、Method別の列/行/byte/memory上限を全件検証する。独立承認や署名鍵を要求しない。
- Local OS PrincipalはProduct ProjectMembershipを代替する認証ではない。初期対象は非root EUID所有のprivate local ext4/XFS root/0700、row file/0600で、safe dirfd・Path・same-FSを検証する。独立ACL/xattr/namespace/mount visibility証明やCI/container環境種別判定を要件化しない。同一UIDとOS管理者からの隔離は保証しない。stdout/stderr/log/exception traceに個票やsecretを出さない。
- Customer delivery可否は科学的結果・内部実行の状態とは別。GPL系Backendを含む受領者別Bundleの法務レビュー未完は `CUSTOMER_DELIVERY_BLOCKED` として扱う。

## 9. 恒久Interface Contract Test

| ID | Test | 失敗なら拒否する条件 |
|---|---|---|
| IO-E11-01 | Artifact key traversal / symlink / race | root外read/write、symlink attack |
| IO-E11-02 | Multi-artifact crash/fault injection | marker無し、hash mismatch、途中bundle |
| IO-E11-03 | Same run_id retry, content equivalence | request hash不一致で再利用 |
| IO-E11-04 | JSON AR topology round-trip | DISCONNECTED/ALL_REAL/無界endpoint喪失 |
| IO-E11-05 | Graph endpoint/lag/GraphVersion round-trip | circle消失、parent欠落 |
| IO-E11-06 | Restricted CATE Parquet/summary/CLI leakage | opt-in無しの個票公開 |
| IO-E11-07 | Backend/env/lock metadata readback | 適用不能Versionや不明依存の成功扱い（内部CLIでSBOM非必須） |
| IO-E11-08 | immutable run／partial Manifest rejection | stale hashes、non-atomic backend |
| IO-E11-09 | Product v2 reader regression | legacy Manifestを新Bundle Schemaとして誤解釈 |

参照：[CLI / Scientific Port](23_41_cli_scientific_ports.md)、[Results/Artifacts/LineageのBD](../22_product_basic_design/22_09_results_artifacts_lineage.md)、[Existing Product Artifact Port](../30_detailed_design/30_50_persistence_artifacts.md)。

### AR・Privacyの意味的検証

AR集合は`EMPTY/ALL_REAL/DISCONNECTED/UNBOUNDED/BOUNDED`の5分類。`EMPTY`は数学的に正常に反転した0成分で`AVAILABLE + inversion_evidence`と共存しうる一方、計算失敗は`FAILED + reason`。端点で双方openの接触区間はgapを保存する。非退化なB0/B1 HC1 ARの非空条件はMethod固有Validatorで判定し、CodecやSchemaの検証を統計的Coverageの証明としない。

行出力はStudyの単一明示opt-inを実行UIDのprivate root・Method別schemaとAND検証し、不成立なら個票を生成せずexit3。出版前の検証だけでなく、ReaderもMarker/Manifest/Filesの実bytes・size/type、private Artifactの権限とLineageを再検証する。

### 9.1. Class・Portとの単一Authority／互換性

`ariadne.interfaces.cli.local_causal.manifest.LocalRunManifest`はManifest ValueのSchemaとstrict bytes射影を所有し、`ariadne.interfaces.cli.local_causal.manifest_reader.LocalManifestReader`が発行済みBundleの独立readbackを担当する。`LocalArtifactPublisher`は同一FS run単位のatomic publicationを担い、既存`product.ports.artifact_store.ArtifactStorePort`の単一File/Object storeを置換しない。`GraphEvidence`と`EffectOutcome`の科学的意味はCausal Domain側のValue/Validatorで検証する。

Schemaの`e11-local-*/1`、`e11-commit/1`、`e11-json-jcs-rfc8785/1`は既存Wire識別子であり、文書名に含まれるEnhancement番号とは別の**Version互換契約**として維持する。将来改訂する際は明示的Version dispatch／migrationと旧Readerの回帰検証を必要とし、表示上のファイル改名だけで変更しない。

## 10. G05 Local row intermediate Artifact contract

### 10.1. Opt-in and compatibility

- 対象は一般権限Linuxユーザーがlocal ext4/XFS上で生成する個票中間成果物。実行者自身による明示的な出力指示であり、独立Approver・Ed25519署名・署名鍵Store・失効を求めない。現行Local CLIでは独立承認は非提供。
- Studyは既存`e11-local-study/1`を保持。`privacy.row_export_requested=true`を唯一の明示出力選択とし、未公開`privacy.policy_ref`はStudy Schemaから削除、未知Fieldとして拒否する。
- `RESTRICTED_ROW_LEVEL`、対象Methodの`ApprovedRowSchema`、許可列順・row ID・dtype・max_rows・max_output_bytes・max_memory_bytesを照合。Method固有数値や列名を推測しない。
- 実行EUIDが所有するprivate TrustedRoot・同一local filesystem、root/staging 0700、row artifact 0600、実行UID/owner/mode/FS/symlink/dirfd安全性を実行時に確認。rootまたは同一UID processからの分離は保証しない。
- 初期拒否はexit3、Source iteration0、row bytes0、aggregateへ暗黙fallbackしない。認可後のprivate staging失敗は公開せず、過去の生成bytesが0だったと偽らない。

### 10.2. Authorized bounded Parquet and G01 publication

1. `LocalPrivacyPolicy.authorize(*,study,root,principal,output_shape)`でStudy、UID/root、Method出力適格性をAND検証し、`filter_export_columns`で列順を確定する。
2. Owner採用済み`RowEffectsParquetWriter.write(*,source,study,decision,selection,sink)`とFactory/Serializer/Deferred Source署名は維持。Source.schema()とMethod別RowSchemaを検査した後、Study opt-inかつOS適格性を確認した時のみ`read_rows()`を反復し`max_rows+1`で超過を拒否。重複行ID/unknown columns/不正dtype/NaN/Inf/上限超過はfail closed。
3. `row_effects.parquet`、media type `application/vnd.apache.parquet`、classification `RESTRICTED_ROW_LEVEL`を既存G01 `StagingArtifactSink.stage_bytes`へ渡す。Writerが直接final runs/、Manifest、markerを発行することは禁止。G01 Publisherが唯一のatomic no-clobber authority、Readerが独立readbackを行う。
4. Stage/Seal/Publish前にroot/UID/FS identity/同一Sinkとinput hashを再検証。異常時にcommit markerなし。行値をResult/Manifest/status/CLI stdout・stderr・logに転記しない。

### 10.3. Independent acceptance

`IO-E11-06`：Study単独opt-inのtrue/false/未指定正負例とUID/Root/Method不適格負例、wrong UID/root、owner/mode/symlink/dirfd/cross-filesystem、pre-authorization Source iteration0、row/byte/memory/column/schemaエラー、実ext4/XFSでのParquet読戻し、G01 fault injection/Marker/Readback/旧v2 regressionを必須とする。署名・鍵rotation/失効試験は対象外。実行証拠・Method別RowSchema/Parquet ABIは未確認であり、07/Gate999/Freeze/Coding AuthorizationをPASS扱いしない。

## Local bundle and evidence invariants

Local Graphは内容hash・入力由来を独立に持ち、Product GraphVersion IDを要求・発行しない。現行Local GraphのProduct ID欄はnullとし、未対応のnon-null importを拒否する。個票ParquetはStudyで明示要求された場合のみprivate TrustedRootとMethod固有OutputSchemaにより制限し、G01 staging/Publisher/Readerを通じて公開する。Manifest・commit marker・実ファイル検証・no-clobberは必須。科学証拠は全Methodについて必要であり、後続統合での再利用は実装・Backend・Fixture・Reference・判定条件の推移的依存が不変と検証できる場合に限る。

## Method-specific non-scalar payloads and file authority

Local Effect Result is scalar-only in its `point` member; for a Method whose target is a conditional-effect function, an event-time vector, or SCM time-indexed counterfactual gap, the scalar point is `NOT_AVAILABLE` with a non-scalar reason. The Manifest shall additionally inventory a typed internal artifact, with its own verified SHA, method and input/Study lineage; no cyclic Result→Artifact→Result hashes. For P2-M01–M08 the internal `cate_surface.json` contains evaluated effects only on an explicitly predeclared non-observed design grid; IV conditional structural slopes and non-IV CATE must be separately tagged. Person-level `X_i` or effect values are not written there; the separately approved G05 bounded Parquet policy controls those. For P3-M05, `event_time_effects.json` contains event-time/cohort/vector effects and a reference-period/pretrend contract. For P3-M12, `scm_gaps.json` contains observed, synthetic counterfactual and their difference for each PRE/POST time point, donor/preperiod/objective references, and point-only inference. P1-M01–05 publish typed `identification.json` and no Effect Result; P1-M12–20 publish typed `diagnostics.json` and no fictitious Effect Result. Internal draft shapes are owned by `schema_drafts/internal_scientific/`; cross-file Method/Estimand/Operation/ContentRef/Status consistency, evidence quality and numerical semantics are validated independently of JSON Schema.

### P3-M06 ITS component Artifact (internal draft)

P3-M06 has two explicitly declared Config variants. For `effect_components=LEVEL`, `result.json` contains the finite scalar β_L at the declared intervention instant, and `its_components.json` contains only this level component (`slope=null`, no post-horizon effects). For `effect_components=LEVEL_AND_SLOPE`, the scientifically requested outcome is vector/function β_L, β_S and optionally predeclared τ(t0+h); therefore `result.json.point={availability:NOT_AVAILABLE,value:null,reason:{code:NON_SCALAR_TARGET},unit:null}` and the required `its_components.json` carries the typed components. No scalar β_L may be silently substituted for the multi-component target. For both variants `status.json.point_availability` equals the corresponding Result nested availability. Inference/interval for each component or designated horizon is only AVAILABLE where HAC/serial-covariance assumptions and independent Method-level reference support it; componentwise intervals are not simultaneous joint confidence coverage. New internal Schema: `schema_drafts/internal_scientific/e11_its_components_draft1.schema.json`. Its `study_ref`/`design_ref`, intervention date, `horizon_predeclaration_ref` (mandatory for any horizon row), finite estimates, predeclared unique nonnegative integer h, `observed_rows_included=false`, publisher inventory and readback are required. No observed individual data, silent horizons, fabricated CI, new public E11 Result version or Product GraphVersion/DB integration. Current internal draft is not scientifically or independently frozen; test with actual validated candidate and independent DGP-014/NEG-023.

### P3-M04 DiD initial 2×2 ATT / deferred STAGGERED (Owner DEC-S09-P3M04-01=A)

`P3-M04` ESTIMATEの初期positive Outputは、明示的に`design_variant=DID_2X2`かつ科学/Backend/Design/cluster適格である場合に限るscalar ATTの`result.json`（Effect Result）である。`STAGGERED`はrecognizable Config syntaxとして保持しても**scientific capability=DEFERRED**であり、Operation/Method preflight時にtyped `SCIENCE_CONTRACT_NOT_AVAILABLE`／`CAPABILITY_UNAVAILABLE`（exit4）で停止する。成功RunのResult/Manifest/Marker、Estimator実行、単一TWFE scalar、P3-M05への自動ルーティングは発生してはならない。Schema受理は科学実行許可ではない。将来`ATT(g,t)`等を初期提供とするには別Owner決定・typed Output/Inference/Referenceが必要。構文誤り・unknown variantはstrict validation exit2と区別する。


### Publication authorization and bundle privacy join (local scientific CLI)

A staged local bundle is a candidate, not proof of authorization or committed status. The `seal` path binds an internal `PrivacyDecision` to the same Study/run ID, JCS request hash, verified root FD identity and current principal; the Publisher checks *actual* staged Study bytes and all Inventory descriptors, then re-evaluates policy. Denied/missing/forged or mismatched decisions (run/hash/root/UID/class/output shape) prohibit sealing the Marker and final rename. The public `e11-local-study/1`, Status, Manifest, Marker and six-field ArtifactDescriptor shapes are unchanged; the decision is not serialized as a new field. Independent Reader still validates all final bytes/permissions and no result is reported complete until readback.


### G01 Manifest/Study/Status exact-value contract and validation split

For G01 graph-positive, required inventory is exactly study.json, status.json, graph.json; for a scientifically legitimate graph-negative, exactly study.json, status.json, diagnostics.json with null Graph refs and exact reserved SCI_NO_ADMISSIBLE_PAG reason in the factory tuple and Status list. Graph-positive requires empty negative reason tuple and Status reasons. Five-field input Question/Design/Dataset refs must be equal to Manifest lineage; `Study.inputs.graph=null` is **not** equal to generated `Manifest.lineage.graph`, whose final `ContentRef.relative_key` is `runs/{run_id}/graph.json` while staging descriptor key is `graph.json`. Match exact graph file-byte SHA/media after bundle prefix mapping; never confuse Graph semantic content_hash. Factory/from_payload structural checks, actual staged file bytes, cross-file Study/Status contents, scientific P04 source proof and committed Reader are separate authorities. Public schema/ArtifactDescriptor field count is unchanged.


### G01 publication decision equivalence semantics

During seal the `PrivacyDecision` carries only a transient immutable value assertion; it is not a public Manifest field, issuer-signed proof or identity capability. Candidate publication requires independently valid staged Study/JCS/run/hash, actual artifact inventory, live root FD/UID and a **trusted re-evaluated** permitted Policy result equal field-for-field to the supplied decision. Reconstructed identical values are equivalent, not automatically rejected as forged; a fabricated allow which disagrees with Policy or physical facts fails closed before Marker/rename. No change to published Study/Status/Manifest/Marker/ArtifactDescriptor shapes, row export scope or Reader checks.


### G01 DISCOVER Graph-negative `diagnostics.json` internal strict profile

**Applicability:** G01 only, Operation `DISCOVER`, Method `P1-M06`, only for scientifically supported Graph-negative. Normative **internal-only** profile: `schema_drafts/internal_scientific/e11_g01_discover_negative_diagnostics_draft1.schema.json`. JSON object has exactly four required keys: `run_id` (same `^[A-Za-z0-9_-]{1,128}$` as Status), `operation` literal `DISCOVER`, `method_id` literal `P1-M06`, `reason_codes` array **exactly** `["SCI_NO_ADMISSIBLE_PAG"]`; no optional keys or public `schema_version`. Decode JSON with strict UTF-8/duplicate-key rejection and reject top-level non-object; no arbitrary `{}`/`[]`/other method diagnostic. Join `run_id` with Status and Manifest and exact reason list with Status.reason_codes and the internal `ValidatedRunEvidence.graph_negative_reason_codes` tuple. `technical_status=COMPLETED`, `schema_dispatch.graph=null`, `lineage.graph=null`, and exact inventory `study.json/status.json/diagnostics.json` required. Descriptor `sha256` and `size` check real bytes **in addition to**, not instead of, strict semantic validation. P02 Publisher enforces before Manifest/Marker and rename; Reader independently revalidates after publish. Empty/status-only or invented scientific negatives are invalid; P04 must provide a genuinely justified negative or return an appropriate technical/backend error. No new public version/schema/Port.


### Local GraphProvenance typed wire and reference authority — AMD-E11-G01-P03-001 candidate

Existing public Graph `provenance` object now has exactly six mandatory fields: `method_id` nonempty string, `backend` nonempty string, `ci_test` string or null (G01 must be `fisherz|chisq|gsq`), `assumptions` unique nonempty-string array of **declared** assumptions (no claim that underlying assumptions have been proven), `source_refs` exact object with `question`, `design`, `dataset` five-field ContentRefs, and `parent_graph_ref` null or a five-field ContentRef. No extra nested keys, no new Graph top-level keys or version. For G01 DISCOVER, method_id=`P1-M06`, backend=`causal-learn`, ci_test exactly `Study.method.config.indep_test`, `source_refs` exactly equal Study.inputs and Manifest.lineage question/design/dataset and the actual referenced bytes must pass trusted root/ContentRef verification; first standalone run requires parent null. The source refs are input artifacts, never `Manifest.lineage.graph` (which is the generated output). A scientific successor may identify a real immutable parent via ContentRef, and must validate its actual file SHA256 and the referenced Graph's own internal semantic content_hash separately, plus reject self/cycle. Existing `Graph.content_hash` is SHA256(JCS(Graph minus own digest)); external five-field ContentRef.sha256 is SHA256(completed graph file exact bytes). Schema conformance alone cannot verify filesystem bytes or assumption truth. Product GraphVersion IDs stay null on current Local wire. Existing P02 Reader validation is currently weaker: completed-Package compatibility/extension is a **separate Owner approval matter**, not implicitly authorized by this change.
