# {{PROJECT_NAME}} {{ENHANCE_ID}} {{GATE_ID}} テスト指示書 — Gate Verification Contract

**Document class:** Primary Execution Contract  
**Self-containment:** MUST — Test / Audit AgentがGate acceptanceを判定するためのnormative criteriaを本書内に保持する。

- Project: {{PROJECT_NAME}}
- Enhancement: {{ENHANCE_ID}}
- Gate: {{GATE_ID}}
- Protected inputs: {{REPO_RELATIVE_PROTECTED_PATHS_OR_NONE}}
- Guarantee paths: {{REPO_RELATIVE_UPSTREAM_GUARANTEE_SURFACES}}

## 1. Acceptance authority

本書07がoriginal Gate Acceptance Criteria authorityである。Work Package completion、Coding self-check、Completion Reportの`READY_FOR_TEST`をGate acceptanceへ読み替えない。

## 2. Gate objective / acceptance claim

{{GATE_OBJECTIVE}}

PASS後にdownstreamが依存可能になるcontract:

{{DOWNSTREAM_USABLE_RESULT_AFTER_PASS}}

## 3. Effective verification context

本Gateを判定するために必要なsemantic assumptions / protected constraintsを、06を読まなくても理解できる粒度で記載する。

{{EFFECTIVE_VERIFICATION_CONTEXT}}

## 4. Required verification inputs — evidence / observation targets

- Implementation Completion Report: {{COMPLETION_REPORT_PATH_TO_BE_SPECIFIED_AT_EXECUTION}}
- Fixed Trial Candidate SHA: Completion Reportから取得
- Tested Repository State: Test Agentが実測して記録
- source / test / migration / runtime state: current observable facts
- previous PASS evidence: {{PREVIOUS_PASS_EVIDENCE_OR_NONE}}
- applicable remediation context: {{REMEDIATION_CONTEXT_OR_NONE}}

これらはevidence / fact sourceであり、本書のAcceptance Criteriaを外部から補完するためのnormative sourceではない。

## 5. Candidate identity audit — MUST FIRST

1. Fixed Trial Candidate SHAを取得する。
2. 管理branchでrole-aware readinessを実施し、current Authority record SHAとCandidate pathsの同一性を確認する。
3. clean detached worktreeでexact Fixed Candidateをcheckoutし、actual tested SHAを記録する。
4. 独立Oracle/fixture/期待値のapproved identityと環境を確認する。外部harnessが必要なら本書の事前規定で別途pinする。
5. candidate / authority / verification identityが不明なら本体testへ進まずBLOCKED。

## 6. Acceptance Criteria

| AC ID | Criterion | Required evidence | Severity |
|---|---|---|---|
| AC-{{N}} | {{CRITERION}} | {{EVIDENCE}} | MUST / SHOULD |

ACは本書内にcomplete formで記載する。「06の要件を満たすこと」のように外部contractへ委譲しない。

## 7. Test Item plan

| Test Item ID | Name | Covers AC | Primary test layer | Gate blocking | Method |
|---|---|---|---|---|---|
| 001 | candidate_identity | META | META | YES | repository / diff audit |
| {{ITEM_ID}} | {{NAME}} | {{AC_IDS}} | META / UNIT_DOMAIN / API_INTEGRATION / FRONTEND_CONTRACT / BROWSER_E2E / OTHER | YES / NO | {{METHOD}} |

`999`はGate Decision reserved。

### 7.1 Test layer allocation

各Acceptance Criteria / Test Itemについて、最もdeterministicでfailure localizationしやすいprimary test layerを選ぶ。詳細correctnessをBrowser E2Eへ集中させない。

```text
Unit / domain tests
    = domain rule / validation
API integration tests
    = request / response / persistence contract
Frontend contract tests
    = caller payload / rendering contract
Browser E2E
    = critical user journey の real cross-layer connectivity
```

### 7.2 Gate blocking Browser E2E — conditional

Gate blockingとして維持するcanonical Browser E2E suite全体は原則3〜5本程度のcritical user journeyに限定する。本Gateの07は、そのcanonical suiteから本GateのACにrelevantなsubsetだけを選択する。Browser surfaceがないGateは0本でよい。各Gateへ3〜5本ずつ追加してsuiteを増殖させない。canonical suite全体が5本を超える場合、lower-level testでは代替できない理由をauthoring recordへ残す。

各Browser E2E Test Itemには最低限以下を本書内で具体化する。

- critical journey / cross-layer boundary
- canonical command / method
- clean/current-source environment bootstrap / teardown rule
- semantic synchronization point
- observable behavior assertion
- failure evidence requirement
- failure classificationとFAIL / BLOCKED boundary

共通方針は`40_operator_workflows/BROWSER_E2E_GATE_POLICY.md`に保持してよいが、Test AgentがGate判定するために必要な具体的ruleを本書外へ委譲しない。

### 7.3 Guarantee-driven independent verification

ACごとに保証主張、risk、必要証拠、primary layer、独立性、固定Candidate・環境、判定条件を具体化する。Unit/Component/Contract/E2E/科学的反復は保証対象から選び、同一保証のために一律全層を重複実行しない。独立Reviewerは実装と更新済み内部詳細設計の整合、および上位契約への適合を確認する。期待値・Oracle・閾値は独立管理され、Coding self-checkやcandidate outputから生成して合格の根拠にしない。

| Claim / AC | Risk | Evidence / layer | Independence | Candidate / environment | Decision rule |
|---|---|---|---|---|---|
| {{CLAIM}} | {{RISK}} | {{EVIDENCE}} | {{INDEPENDENCE}} | {{ENVIRONMENT}} | {{RULE}} |

### 7.4 Long-running verification — conditional

長時間反復は固定Candidate、runner、環境、設定、DGP/seed、試行数、失敗分母、閾値、停止・再開規則、資源予算を正式実行前に登録し、必要なOwner実行許可を得る。Agentは計画・準備・起動指示・終了後評価を担当し、計算は独立プロセスへ委ねる。ログ、Ledger、attempt ID、exit、子process回収、切断後状態、再開時の同一性を検証する。中断・欠測は事前規則に従い、未完了をPASSにしない。正式経路pilotでCPU/wall/RSS・起動・監視・記録費用と変動を測定し、余裕と停止規則を設定する。結果観測後に閾値・回数・予算を選択的に変更しない。

Cold経路固有のIPC、分離、timeout、障害回収、技術失敗率はColdの証拠で評価する。Warmを科学反復へ採用する場合、固定Candidate・backend・DGP・seed・configのpaired比較、全CI/endpoint/diagnostics・正負例・失敗分母、順序・乱数・cache・例外後・RSSの状態汚染評価を事前に行う。複合失敗確率の統合規則は独立承認する。同等性が未証明なら既承認Cold条件を維持する。batch/常駐/並列化は再現性と実測により判断する。共通Runner新設を必須としない。

## 8. Protected passed-Gate regression

| Previous Gate | Protected semantic | Regression Test Item | Required result |
|---|---|---|---|
| {{GATE_OR_NONE}} | {{SEMANTIC}} | {{ITEM_ID}} | PASS |

変更影響閉包と共通重要機能を基準に対象を選定する。baselineとcandidateを比較可能な環境で検証し、raw resultとdispositionを分離する。NEW_REGRESSION / PRE_EXISTING_FAILURE / ENVIRONMENT_BLOCKED / NOT_VERIFIED / OUT_OF_SCOPEを区別し、対象外や未実施をPASSにしない。既存FAILは同一失敗の再現だけで免責せず、そのassertionで評価されなかった残りの保護不変条件も確認する。既存FAILを非blockingと扱える条件は本書内に具体化するかOwnerの限定判断を得る。必須証拠不足はBLOCKED、真のMUST AC違反（科学的違反を含む）はFAIL。

## 9. Transition Debt audit

| TD ID | Expected after Gate | Scope / exit criterion | Test Item |
|---|---|---|---|
| {{TD_ID_OR_NONE}} | OPEN / CLOSED / NONE | {{CRITERION}} | {{ITEM_ID_OR_NA}} |

## 10. Test Agent prohibited work

- production code modification
- automated test code modification
- migration modification
- dependency modification
- Acceptance Criteria modification
- implementation repair
- package checkpointをFixed Candidateへ勝手に差し替えること

## 11. Evidence requirements

各Test Item Reportに最低限:

- Fixed Trial Candidate SHA
- Tested Repository State full SHA
- exact command / method
- exit code
- relevant raw evidence
- observed Facts / Interpretation separated
- AC mapping
- protected Gate / TD relation
- reproduction procedure

Browser E2E Test Itemでは、利用可能な範囲で追加して以下を要求する。

- Playwright trace / screenshot / video
- browser console / page errors
- relevant network request / response（URL / method / request body / response status / response body。secretはredact）
- API / worker logs
- Compose / service state
- failed synchronization point / assertion
- failure classification: `PRODUCT_INTEGRATION_DEFECT / TEST_IMPLEMENTATION_DEFECT / TEST_ORCHESTRATION_DEFECT / TEST_ENVIRONMENT_DEFECT / UNKNOWN`

HTTP status単体をroot causeとせず、intentional negative responseとactual failing assertionを区別する。

## 12. Decision semantics

### PASS
全MUST AC、candidate identity audit、required regression、blocking TD conditionが成立。

### FAIL
test実行可能であり、Fixed Trial CandidateがMUST ACまたはprotected contractを満たさない。

Browser E2Eの場合、`PRODUCT_INTEGRATION_DEFECT`等としてproduct / contract violationがevidenceでverifiedされていること。

### BLOCKED
environment / prerequisite / candidate identity / contract ambiguity等により妥当なproduct判定ができない。Browser E2Eの`TEST_IMPLEMENTATION_DEFECT / TEST_ORCHESTRATION_DEFECT / TEST_ENVIRONMENT_DEFECT / UNKNOWN`によりproduct correctnessを判定できない場合も原則BLOCKEDとし、product FAILへ読み替えない。

## 13. Remediation Trial handling

formal FAIL後のnext Trialでは08が存在し得る。

- `08 DELTA`: Test Agentへ08を追加contextとして与える場合、07のACは本書のままimmutable。08はfailure-specific test method / re-verification deltaを定義できるがACを変更できない。
- `08 CONSOLIDATED`: operatorが08をnext Trialのeffective remediation contractとして使用する場合でも、Gate acceptance claim / ACの変更は認めない。08内のverification requirementと本書ACが衝突した場合は`BLOCKED_CONTRACT_AMBIGUITY`。
- Browser E2Eがtriggerの場合、formal FAIL remediationへ渡すfailure factsはproduct / contract violationがverifiedされたものに限定する。test implementation / orchestration / environment defectだけでproduct判定不能ならBLOCKEDとして扱い、production remediation 08を自動生成しない。

## 14. Required outputs

- `30_test_report/GATE_ID/TrialTRIAL_NO/ENHANCE_ID-GATE_ID_TRIAL_NO__TEST_ITEM_ID_*.md`
- `30_test_report/GATE_ID/TrialTRIAL_NO/ENHANCE_ID-GATE_ID_TRIAL_NO__999_gate_decision.md`
- PASS / FAIL / BLOCKED後に停止

## 15. Authority and guarantee metadata

Gate-local 05_gate_authority.jsonが実効承認を判定する。Protected inputsには本書以外の独立Oracle、期待値、fixture、科学設定、上位契約等の固定対象をrepository-relative pathで列挙する。Guarantee pathsにはPASS後に下流工程が依存する保証を実現するsource/schema/dependency/runtime等の閉包を指定する。過小な閉包指定は承認審査で解消する。変更があれば既存999を無条件に再利用せず、影響する保証の再評価を行う。旧999、Candidate、実行証拠は保存する。
