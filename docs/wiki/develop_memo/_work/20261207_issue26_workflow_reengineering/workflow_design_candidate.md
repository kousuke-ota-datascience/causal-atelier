# Workflow design candidate — Issue #26

## 1. 適用範囲と保護

本書は改訂候補であり、現行templateの実行authorityではない。対象はEnhancement開発の設計、実装、独立検証、承認、再開。製品意味・科学閾値・公開API・Schemaを変更しない。旧E11の実行やGate PASSを許可しない。

## 2. Normal workflow

1. Authorは目的・要求・基本設計・公開契約・重要な責務/依存方向・Privacy・互換性・委譲境界・独立受入条件・必要な回帰を確定し、Gate/Package分割を保証主張に基づいて行う。Package/Assemblyは必要時だけ使用し、Trialは独立検証対象の候補を識別する。
2. 独立Reviewerは上位契約の整合性・依存閉包・互換性、独立Oracle/期待値と科学計画を審査する。Ownerは対象内容の固定とCoding権限を明示する。同一承認操作で別々の意味を持つ判断を記録する方式は検討可能だが、明示しない許可を推定しない。
3. Agentは最小IDと実体化済みpromptから対象を解決し、指定scopeに限定して設計・実装・開発者テストを行う。A/Bを別ルートにせず、利用可能な詳細設計がなければ作成(A)、存在すれば妥当性確認のうえ改訂(B)。詳細設計は実装と同期する。
4. Coding完了後に内部設計と実装の整合、公開契約と保護回帰、候補同一性を確認し、独立検証に渡す。Candidateは完全commit SHAで固定。複数Packageの場合のみAssemblyを行う。
5. Independent Test Agentは07・独立期待値・固定Candidateから実行し、999のPASS/FAIL/BLOCKEDを記録する。独立科学証拠不足はBLOCKED、真正な契約不合格はFAIL。PASSのみ後続Gate依存を充足。報告追加は検証対象を変更しない。

## 3. Authority and identity

| 問い | Authority |
| --- | --- |
| 何を実装するか | 凍結対象の06/assigned Pxxと明示した上位契約のclosure |
| 何を検証するか | 07と独立管理されたOracle/fixture/期待値/閾値のclosure |
| どの対象に実行を許可したか | Ownerの正規承認記録。対象run/Gate/Package/Trial・role・scope・完全commit・対象path/blob・承認種別・明示的失効/置換関係を解決する |
| 何を実行するか | Completion Reportの固定Candidate完全SHA、実行構成・lock・環境の固定識別子 |
| 合否は何か | 独立999。対象contract/Candidate/evidenceの識別子を参照 |

06/07の発行時status、README、Issueのclose、最新HEADは実行許可を与えない。承認記録はOwner由来を検証し、Agent自己発行を拒否。管理記録には承認対象自身を含めず、循環参照を避ける。契約固定対象は明示した依存閉包のGit path/mode/blob同一性を用いる。全commit SHAは再現・履歴のため維持。候補実行は必ず固定commitのclean checkoutで行う。

Resolver手順: repository/branch/run identityを確認 → 対象06/Pxxまたは07と必要な上位契約を一意に解決 → Owner記録の対象・範囲・由来・失効関係を照合 → 固定時と現時点の閉包同一性を検証 → 役割別の必要依存とCandidate/999を照合 → readyまたは理由付きBLOCKED。最新日時、文字列FROZEN、承認記録の存在だけを採用しない。複数有効記録が矛盾、未知依存、読めない対象、欠落、失効、対象外は停止する。Coding側へ独立期待値を開示せず、Orchestratorが必要な許可判定のみ渡す。これはLLMの指示上の情報分離であり、真のアクセス制御が必要な場合は別の権限設計が必要。

### 3.1. 変更分類

- 管理・証拠追加のみ: closure・候補同一性が確認できれば既承認を維持。
- 委譲された内部設計/実装: 上位契約のFreezeを維持。変更Candidateの影響検証と独立受入を更新する。Coding authorizationの範囲外なら停止。
- 上位契約・独立期待値・科学意味・公開契約の変更: Owner判断、変更契約と影響依存の再審査/再認可。旧証拠は対象同一性が証明された保証主張に限り再利用。
- 不明/矛盾: 自動継続や一括失効で補わず、理由と必要判断を提示。

## 4. Delegated design and remediation

Coding Agentは内部Class、private method、非公開interface、内部データ構造、局所refactorを、意味・公開契約・重要依存方向・セキュリティ/Privacy・独立受入条件を維持できる場合に選択する。既存詳細設計内に上位契約が混在する場合は事前に抽出して固定し、内部設計と区別する。A/Bの選択理由・採用設計・修正理由・影響範囲・開発者テストを20に記録し、30詳細設計のストック知識を実装に同期させる。独立Reviewerは上位契約適合・設計/実装整合を確認する。

Blockingを発見したら、観測・再現・期待値・局所原因候補・影響範囲を確認。委譲内なら最小修正・回帰・記録・再開。契約矛盾、影響不明、重大な設計選択、権限外、科学的閾値変更の場合はOwnerへ論点・選択肢・証拠・影響を提示。独立Testのharness修正と製品FAIL remediationを分ける。Codingは独立Oracleや期待値の調整で合格させない。

## 5. Verification and long runs

保証主張→risk→必要証拠→層→担当→候補/環境→判定条件を07で定義する。Unit/Component/Contract/E2E/Science/Formal acceptanceは重複実行の命令ではない。変更影響と共通重要機能を対象とし、除外の根拠と未検証の影響を記録。候補とbaselineを同一適用条件で比較し、PRE_EXISTING_FAILURE / NEW_REGRESSION / ENVIRONMENT_BLOCKED / NOT_VERIFIEDを区別する。既存FAILは自動免責でなく保護契約への影響と明示的判断が必要。独立科学FAILは受入停止。

正式反復はAgentとは独立したrunnerに委ねる。実行前にcandidate/runner/config/backend/seed/DGP/endpoint/失敗算入/予定回数/予算/停止・再開規則を固定する。起動/終了/exit/ledger/子process回収/途中切断後の同一性を確認し、Agentは計画・起動指示・終了後評価を担当。予算は正式経路pilotのCPU/wall/RSS・起動/IPC/監視費用と分散から決定し、正式結果を見て閾値/回数を調整しない。

Coldはprocess隔離・IPC・timeout・障害回収・Cold失敗率を評価。Warmは統計反復の候補であり、paired comparison、CI/endpoint/diagnostics、seed/状態汚染/cache/例外後/RSS、負例、失敗分母を独立評価するまで正式採用しない。複合FはCold技術失敗の証拠と科学失敗の統合規則を事前に定義する。batch/常駐/並列は測定・再現性・費用対効果が成立してから採用する。

## 6. Acceptance regression cases (planned, not run)

| Case | Input | Expected |
| --- | --- | --- |
| C01 | old DRAFT + valid matching Owner freeze and grant | READY for authorized role |
| C02 | FROZEN display only / missing grant / conflicting records | BLOCKED |
| C03 | report-only commit, unchanged closure | keep authorization, same Candidate |
| C04 | 07 threshold or transitive dependency changed | affected approval/evidence invalid; stop until reviewed |
| C05 | missing/ambiguous runtime identity | BLOCKED, no arbitrary candidate |
| C06 | A no DD / B compatible DD | create/update DD, preserve upper contract |
| C07 | public schema change needed | escalate, no local change under delegated grant |
| C08 | baseline same FAIL / new FAIL / missing env / not tested | distinct classifications, no false PASS |
| C09 | independent science FAIL | formal acceptance stopped |
| C10 | runner exit 0 complete / exit nonzero / disconnect resume | preserve status/ledger; only complete valid run eligible for evaluation |
| C11 | warm changes failure mechanism | no equivalence claim or adoption |
| C12 | old G01 evidence referenced from new run | historical only; no approval/acceptance inheritance |

## 7. Integration plan

Update T README/Appendix first in a staged candidate, then 00 planning and 30 DD template, 06/Pxx/07/08/09, 20/30 evidence templates, 40 all seven role prompts + readiness tooling, preflight and instance materialization. Audit generated prompt self-containment and existing managed blocks. Regenerate MANIFEST after final modifications. Preserve path naming, lifecycle/layer separation, 999 semantics and existing special routes unless explicitly replaced. Determine minimal canonical approval schema/locator only after current artifact census; avoid introducing parallel control sheets. Do not activate a partially migrated template or new G01 until tests and independent review are complete.
