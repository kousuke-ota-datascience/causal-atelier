# Issue #26 S06 独立審査

**Workflow判定は FAIL。候補 `issue26-v1` の正式Releaseは見送り。** 認証済みGitのcheckout確認は通過し、現行90テストとReviewer追加5ケースを再現した。公開されたOperator手順に従った全体コピーでは、manifestで実行対象から除外する履歴14ファイルが新instanceに残った。32条件の内訳は **PASS 24 / FAIL 2 / BLOCKED 6**。 [Issue #26](https://github.com/kousuke-ota-datascience/causal-atelier/issues/26) · [Handoff](https://github.com/kousuke-ota-datascience/causal-atelier/blob/8feb9127af1d7ed58bdbad142c33b1f05c470731/docs/wiki/develop_memo/_work/20261207_issue26_workflow_reengineering/independent_reviewer_handoff.md)

## 1. 審査の識別と根拠

- 2026-12-08 JST。ReviewerはOwnerが指定した本Codexセッション。実装担当セッションとは別に検証を実施し、開発者側の判定は参考にした。Git接続には開発環境の既存認証を使用した。Reviewer専用Git資格情報や実運用の役割別ACLは確認できていない。
- `prototype/ariadne_mvp` の審査SHAは `8feb9127af1d7ed58bdbad142c33b1f05c470731`。認証済み `git ls-remote` と使い捨てクローンのHEAD、Handoff指定の未改変 `checkout()` は一致した。実装基準 `58a627ae34dbce83133b34a3a412fb52752532f9` は祖先で、以後の3コミットの差分はIssue作業記録5件。共通template・製品コード・通常テストに差分はなかった。 [審査対象コミット](https://github.com/kousuke-ota-datascience/causal-atelier/commit/8feb9127af1d7ed58bdbad142c33b1f05c470731)
- 認証済みアーカイブref `archive/ariadne_mvp_e11` は `b19f685d8f464a06dadbc2afd976c108b491bc38`。同じSHAのローカルGit objectから06/07、Owner承認原文、Completion、999、停止記録とmanifestを確認した。固定Candidate `ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96` はアーカイブの祖先で、Completionと999に一致。07 blobは `88482fe1f1517a20875657d14011209985cb296f`。T3-v1保全manifestの50ファイルをSHA-256で再計算し全件一致、ledgerは4,633行、SHA-256は `94bbfa5430961c399e69fcbe5009f42e2237b6c4333669b9baddf864f70ba2d7`。中断2、終了記録4,631、完了セル0は保存済み判定の値。正式T3は `BLOCKED_INCOMPLETE / PROMOTION_NOT_ALLOWED`、010・AC-04・AC-06は未受入。T3-v2の政策決定と実行許可を区別した。 [Archive参照](https://github.com/kousuke-ota-datascience/causal-atelier/blob/8feb9127af1d7ed58bdbad142c33b1f05c470731/docs/wiki/develop_memo/_work/20261207_issue26_workflow_reengineering/g01_archive_reference.md) · [Archive commit](https://github.com/kousuke-ota-datascience/causal-atelier/commit/b19f685d8f464a06dadbc2afd976c108b491bc38)

## 2. 実行と検証範囲

対象はクローン内の `docs/wiki/develop_memo/_work/agentic_enhancement_workflow_template/40_operator_workflows/tools`。WSL2 Linux 6.18.58.1、Git 2.53.0。すべて `PYTHONDONTWRITEBYTECODE=1`。下表はプロセス終了結果。Git・テストのコマンド、環境と標準出力は [実行記録](independent_reviewer_execution.txt)、追加ケースの入力は [Reviewerプローブ](independent_reviewer_probe.py)。

| コマンドまたは操作 | 環境 | 実績 |
|---|---|---|
| `python3 -m unittest -v test_gate_authority test_workflow_evidence test_workflow_metadata test_prompt_materialization` | Python 3.14.4 | exit 0、43/43、1.572秒 |
| `python3 -m unittest -v test_readiness_integration test_issue26_s06` | Python 3.14.4 | exit 0、31/31、12.180秒 |
| `python3 -m unittest -v test_runner_lifecycle` | Python 3.14.4 | exit 0、7/7、13.959秒 |
| `python3 -m unittest -v test_published_template_integration` 初回 | Python 3.14.4、PATHに `python` なし | exit 1、7通過・2エラー、14.206秒。Oracle子プロセスの起動に失敗 |
| `python -m unittest -v test_published_template_integration` 再実行 | 既存venvの `bin` をPATH先頭、Python 3.12.16 | exit 0、9/9、17.690秒。入力ソースは同一 |
| `python independent_reviewer_probe.py <clone> -v` | 同じvenv | exit 0、5/5、7.920秒。各ケースで期待された拒否・検出も評価 |

- **テンプレートの実体化。** 公開templateのmanifest（blob `978877739dc121c9c98a41e62c147fd73dfa46f0`）のactive 84件をpath・SHA-256・byte数・行数まで照合。認証済みクローン内の使い捨てwork rootで、異なる合成Run IDを使い、31なしでprompt/support 8件、31ありで9件。各instanceのruntime tool 5件は原本とbyte一致。7種のpromptは共通preflightとruntime IDの指示を持ち、scienceは30から別grantで起動する。実templateの05例、06/Pxx/07/08、status・checkpoint・Completion・999を使うrole連鎖は合成Git fixtureで検証した。role fixtureの `ls-remote` だけを実ローカルbare Gitへ向け、対象リモートのGit認証は別途実測した。
- **再開と権限。** 正常系でorchestrator、single、package、assembly、test、repair、remediation、scienceを実行。対照は旧DRAFTと有効grant、未承認・撤回・曖昧grant、誤Run/Trial/Package、複数remote URL・不一致ref、欠落/矛盾checkpoint、旧Trial、失効した上流PASS、契約・Oracleの変更とscope外差分。局所回復では変更されたP01の下流にあたるP02を同じTrialとgrantで再検証し、P02の新規製品差分を作らずcheckpointを更新してAssemblyを再開した。独立回帰ではbaseline/candidateのexit `[1,1]` を既存FAIL、`[0,1]` を新規Regression、import失敗を環境不足とした。必須で未実行は `NOT_VERIFIED` かつGateはBLOCKED、レビュー済み影響範囲・共通重要回帰の外は `OUT_OF_SCOPE`。後二者のexitは存在しない。
- **A/B、上位契約、Oracle。** Reviewerが実templateの合成instanceでDDを新規作成し、Bではprivate helperへ改訂した。両commitで独立の3点public behavior assertionがexit 0、scope確認も通過。上位契約とOracleの変更はpost-commit、再preflightともにexit 2。上位契約の停止は実測した。上位契約変更を必要と判断したCoding Agentが論点・選択肢・根拠をOwnerへ提示し、受領される運用は未観測。合成checkout内ではOracle読取りが可能だった。07とOracleの変更制限と、Codingに独立期待値を渡さない実環境の統制は別の保証。
- **独立MUST違反と後続。** Candidate sourceを固定SHAから取得し、候補の出力に依存せず固定した期待値 `p02(6)=12` でsubprocessを実行。Trial01はassertion exit 1、Review側のsynthetic 999 FAIL後の下流singleはexit 2。Trial02は別Candidateと独立assertion exit 0、999 PASS後の下流はexit 0。上流保証surfaceの変更後は再度exit 2。旧Trialの指定は拒否。science grantなし・scienceによる999書込みを拒否。独立Testによる 07 → 実測 → 999 → downstream の判定経路を検証した。
- **正式FAILとBLOCKED。** 正式FAILの直接40は `CONSOLIDATED + SINGLE_EXECUTION` に限定され、DELTAとWORK_PACKAGEはexit 2、旧Pxxへのfallbackもexit 2。08でGate主張またはACを維持できない場合の責務は09/80。BLOCKEDは試験未実測の `NONE` を認め、31が選択済みで分類・同一Candidate・grantを満たす場合だけ同一Trialで外部harness修復を許可する。後付けTest grantで過去999を正当化できないことを公開fixtureで再現した。

### Runnerと07の保証境界

正常終了、子プロセス失敗、launcher終了後のworker継続と重複起動拒否、SIGTERM後の欠番再開、境界でのSIGKILL、watchdog、登録・ledgerの不整合を7ケースで観測。fixtureはPOSIXの別process/session、file lock、per-ID記録、子のwaitを使う。同じWSLホストで別途user systemdから3秒の合成workerを起動し、launcher終了後にworkerの出力を回収した。ユーザーマネージャは `degraded`、`Linger=no`。workerとlauncherのプロセス分離は確認できた。正式Runnerの実行先、ホスト障害・logoutをまたぐ耐性、実負荷中の子process回収、ストレージ耐久性、CPU/wall/RAM制限と失敗分母への反映は別途実証が必要。

07 §7.3–7.4、Appendix §6、30 promptは、保証主張ごとの層・独立性、固定Candidate・環境・登録、終了証拠、attempt identity・欠測処理・再開・stop ruleを要求する。pilotは正式経路でCPU/wall/RSSと起動・監視・記録費用を計測し、分散と余裕を見て事前上限と停止規則を定める。実行中に科学閾値・予算を選択し直さない。Cold固有のIPC・分離・timeout・障害率と、Warmの科学反復は対応する証拠で評価する。Warmの採用にはCandidate/backend/DGP/seed/configを揃えたpaired比較、CI・endpoint・diagnostics・失敗分母・正負例・不適格例・状態/cache/例外/RSSと複合指標の統合規則が必要。Warm・batch・常駐・並列の導入は保留。旧Cold計測・Warm外挿から同等性や純費用削減を推定していない。新G01のpilot・定量予算・具体的な登録と科学検証は、Release後の新Runで確立する。

## 3. 指摘と解除条件

| ID | 状態 | 観測と影響 | Releaseに向けた措置 |
|---|---|---|---|
| R1 | FAIL | Appendix §1はtemplateを先にcopyしてからmaterializerを実行する。原本の全体コピー後に同じCLIを実行するとexit 0、31は除去するが `_bkup` の14ファイルを残す。manifestはこの履歴のinstance化を除外する。CLIの責務がprompt/toolに限られていても、現手順を文字どおり実行した結果は有効inventoryの境界と食い違う。 | Operatorの正本手順にactive manifestからの選択コピー、または `_bkup` の明示除外を組み込む。案内またはツールの修正後、記載の標準手順で実体化し、生成結果から履歴が除外されることを再検証する。 |
| R2 | BLOCKED | CLIのwrite guardは独立Oracleの変更を拒否。共有の完全checkoutからは読める。07/05/READMEはOperatorの信頼済み入力と役割分離を前提とする。実環境で独立期待値がCodingへ渡らず、独立側だけが正本を変更できることを示す役割別証拠がない。 | Owner/Operatorが採用する役割別の入力境界と更新統制を示し、Coding側・独立側それぞれでアクセス範囲を実測する。独立側の期待値・Oracle変更は元の受入基準とOwner判断に結び付ける。 |
| R3 | BLOCKED | 上位制約変更の検出・停止と09への指示を確認した。CodingからOwnerへの具体的な送達とOwner側のトリアージ結果は未実証。 | 別役割で合成の上位契約矛盾を一件起こし、変更を止めて論点・選択肢・根拠を渡し、独立した受け手の対応を記録する。製品上の実際の契約変更は不要。 |
| R4 | BLOCKED | POSIX fixtureと同一ホストのuser serviceでプロセス分離を実測した。正式実行先のcontroller/host境界とリソース/失敗処理を裏付ける証拠に届かない。batch/常駐/並列の保留理由は記録済みで、比較実測を伴う採否は未確定。 | Release向けには承認可能なRunnerの運用境界で通常・異常・切断・再開を合成負荷で立証する。各方式の採否は比較実測を取得するか、未決定の扱いと再開条件についてOwnerが受入条件との整合を明示する。正式G01のアルゴリズム・予算は新Runで別に検証する。 |
| R5 | BLOCKED | `issue26-v1` は候補。適用版とrelease SHA、Operatorへの引継ぎ完了は未成立。 | 必須修正と残件を解決し、変更影響のある範囲を独立再審査する。その後Operatorが適用版と正確なRelease SHAを記録する。 |

## 4. Issue受入条件の判定

順番はIssue本文の32条件に合わせた。PASSは当該Workflow条件と観測範囲についての判定。BLOCKEDは必要証拠または依存する決定が未成立。 [Issue本文](https://github.com/kousuke-ota-datascience/causal-atelier/issues/26) · [開発者側対応表](https://github.com/kousuke-ota-datascience/causal-atelier/blob/8feb9127af1d7ed58bdbad142c33b1f05c470731/docs/wiki/develop_memo/_work/20261207_issue26_workflow_reengineering/acceptance_traceability.md)

| AC | 判定 | 根拠・残件 |
|---:|---|---|
| 01 | PASS | Archive SHA、06/07、272/273と承認参照、Completion、Candidate、999、停止記録、残件を固定参照から追跡。 |
| 02 | PASS | archive ref一致。50ファイルとledgerを再hash。S09/B05補足と正式T3 BLOCKED・昇格不可を保存。 |
| 03 | PASS | `initial_audit.md` のWF-01–15全件に現行規定・観測根拠・採否/保留理由あり。`detailed_audit.md` と照合。 |
| 04 | PASS | README §2–3、04/30 DD・06/Pxxと10/40 promptがA/BをComponent単位の共通工程に定義。 |
| 05 | PASS | 科学・機能・公開契約・互換性・Privacy・Architectureと内部設計裁量、Owner判断条件を確認。 |
| 06 | PASS | Reviewer AでDD・実装を新規作成、public behaviorとrole scopeを実測。 |
| 07 | PASS | Reviewer Bで私有helperにレビュー対象を改訂、DD同期と同じpublic behavior・scopeを実測。 |
| 08 | BLOCKED | 上位契約diffを両gateで拒否し09へ進む規約を確認。Ownerを受け手とするescalationの成立は未実証（R3）。 |
| 09 | BLOCKED | Oracle/07のwrite guardと変更権限の規約は確認済み。実運用で期待値をCodingに渡さない統制、独立側とCoding側の変更権限の実効分離は未確認（R2）。 |
| 10 | PASS | 05・06/Pxx/07、status/checkpoint、Completion、999の責務とcanonical resolverが一意。実署名・ACLは別の運用前提。 |
| 11 | PASS | DRAFT表示を残した有効grantで実際にreadinessが成立。 |
| 12 | PASS | FROZEN表示だけ、欠落・撤回・曖昧grantは実行停止。 |
| 13 | PASS | 管理・証拠のみのcommit後も保護対象と固定Candidateを同一として選択。 |
| 14 | PASS | 保護blob/tree/mode・削除・symlink・checkpoint・上流保証の差分、scope外変更を拒否。 |
| 15 | PASS | 実materializationでfixed identityとruntime Gate/Trial/Packageからcanonical evidenceへ解決。実Git遠隔照合を別途実測。 |
| 16 | PASS | 誤Trial/Package/Run、重複ヘッダ、report不整合、ref不一致、fetch/push URL曖昧で拒否。 |
| 17 | PASS | Appendix §5.1、06/Pxx、31、08/09の局所 recovery と停止条件。既存grantによる同Trial回復を実測。 |
| 18 | PASS | 00/05 reviewに互換性、科学・独立受入、protected closureのチェック。Gate preflightは必須path/DAGを確認する。実装依存の保証は07に残る。 |
| 19 | PASS | WF-09および保管版索引。番号付き原文pathを保ち、索引をruntime authorityにしない。 |
| 20 | PASS | 07 §7、Browser policyで層ごとの保証と証拠・独立性・環境を審査。 |
| 21 | PASS | baseline/candidateの同じassertionと別の新規assertion、missing dependency、未実施と影響外を対照。 |
| 22 | PASS | Cold固有障害とWarm比較・状態・分母・複合指標の要件あり。Warm未採用のため採用時証拠は未発動。 |
| 23 | PASS | 合成MUST違反の独立assertion exit 1、999 FAIL、下流exit 2。再検証のPASSとstale上流の再停止も実測。 |
| 24 | PASS | 07/Appendix/30 promptが独立Runner起動、登録、ログ・Ledger・終了結果・回収と独立999の責務を定義。 |
| 25 | BLOCKED | lifecycle 7/7とuser serviceのprocess境界を観測。正式経路に該当するホスト分離・異常時の資源と証拠の条件は未実証（R4）。 |
| 26 | PASS | 正式経路pilotでCPU/wall/RSS・overhead・不確実性を計測して上限/停止規則を事前設定する方法あり。G01の実測値は新Runで必要。 |
| 27 | BLOCKED | WF-15の保留理由と再開条件を確認。batch/常駐/並列の実測と費用対効果に基づく採否は未確定（R4）。 |
| 28 | FAIL | 主なauthority・prompt・report・toolは合成routeで一致。全体コピーによる履歴混入を再現し、公開手順とmanifestの整合が不足（R1）。 |
| 29 | FAIL | 役割別文書の目的・入力・正本・出力と停止条件を審査。新規instanceのコピーに必要な履歴除外がOperator手順に明示されておらず、別にmanifestを参照しなければ期待結果が得られない（R1）。 |
| 30 | PASS | 全90テスト、追加5ケース、初回のPATHエラー、環境・fixture制約と残件を記録。 |
| 31 | BLOCKED | 新G01の契約・独立AC・grant・Trial/Candidateの確立手順あり。実際の適用版・Release SHAは未確定（R5）。 |
| 32 | BLOCKED | 旧証拠と新Run/work rootを区別する境界は明記。accepted releaseに基づく引継ぎの成立は未確認（R5）。 |

## 5. Release判断と完了確認

認証済み対象SHA、実装基準との差分、アーカイブ、現行全テスト、実template実体化とrole連鎖、Runner保証、全32行を確認した。Releaseの解除にはR1の修正とR2–R5の該当証拠・判断が必要。手動でmanifest選択コピーすれば履歴混入を避けられるが、公開手順の受入には修正と再審査が必要である。

合成のwork rootとfixtureは使い捨てで、GitHubへの合成データ書込みはなし。Reviewerは審査記録・再現プローブ・実行記録だけを元worktreeの指定ディレクトリに追加した。元worktreeのHEADが審査SHAより古いため、審査対象は認証済みクローンで固定した。Release・Issue Close・新規feature branch・G01認可や実行はOperator/Ownerの後続判断として保留。旧G01の記録は履歴として保持する。
