# 30_test_report — Independent Verification証跡の作成ガイド

**Document class:** Authoring Guide  
**Self-containment:** MUST — このREADMEだけでTest Item / 999 Gate Decisionの役割・作成規則・authority boundaryが分かること。

## 1. Purpose

`30_test_report/`には、Test / Audit AgentがFixed Trial Candidateを独立検証したevidenceと、final Gate Decisionを保存する。

## 2. Evidence / decision self-containment

各Test Itemは、そのitemだけでtest objective、criterion、method、observed fact、result、reproductionが分かるようにする。

999 Gate Decisionは特に強いself-containmentを要求し、その1文書だけで以下が分かること。

- tested candidate identity
- Gate acceptance claim
- ACごとの結果
- protected regression / TD result
- PASS / FAIL / BLOCKEDの理由
- PASS時のdownstream reliance
- FAIL時のverified failure facts

外部Test Item / log / source / Completion Reportはevidenceとして参照してよいが、`詳細は001-008参照`だけでfinal rationaleを省略しない。

## 3. Directory

```text
30_test_report/{{GATE_ID}}/Trial{{TRIAL_NO}}/
  {{ENHANCE_ID}}-{{GATE_ID}}_{{TRIAL_NO}}__001_*.md
  ...
  {{ENHANCE_ID}}-{{GATE_ID}}_{{TRIAL_NO}}__999_gate_decision.md
```

## 4. Test Item Report

最低限:

- Fixed Trial Candidate SHA / Tested Repository State
- AC mapping
- exact command / method
- exit code
- raw relevant evidence
- observed Facts / Interpretation
- criterion evaluation
- source mutation audit
- reproduction procedure
- result rationale

Browser E2E Test Itemでは追加して、environment/service state、trace/screenshot/video、browser console/page errors、relevant network request/response、API/worker logs、semantic synchronization point、failure classificationを可能な範囲で記録する。secretはredactする。

Failure classificationは以下を使用する。

```text
PRODUCT_INTEGRATION_DEFECT
TEST_IMPLEMENTATION_DEFECT
TEST_ORCHESTRATION_DEFECT
TEST_ENVIRONMENT_DEFECT
UNKNOWN
```

## 5. Gate Decision — 999

`999`だけがfinal PASS / FAIL / BLOCKED authorityを持つ。

PASS:
- required AC / candidate identity / protected regression / blocking TD conditionsが成立。

FAIL:
- valid candidateをtestでき、MUST AC / protected contract不成立がverifiedされた。

BLOCKED:
- prerequisite / candidate identity / contract ambiguity等で妥当な判定ができない。
- Browser E2Eのtest implementation / orchestration / environment defectまたはUNKNOWNによりproduct correctnessを判定できない場合も原則BLOCKEDとし、product FAILへ読み替えない。

formal FAIL時、failure factsをnext 08 authoring inputとして本文内に要約する。08のmodeはGate Decisionでは決め打ちせず、FAIL analysis後に選択してよい。

## 6. Candidate identity fail-closed rule

Test / Audit Agentはcanonical Implementation Completion Reportから`FIXED_TRIAL_CANDIDATE_SHA`を取得する。current HEAD、最新commit、Package checkpoint、類似Completion Reportを暗黙にcandidateとして採用しない。candidate identityが成立しない場合はproduct verification開始前に`BLOCKED_CANDIDATE_IDENTITY`で停止する。

formal FAIL後はnormal Pxx executionへ直接戻らず、next Trialのcurrent 08 Remediation Contractを作成・freezeしてformal FAIL remediation routeへ遷移する。

<!-- BEGIN MANAGED: V005_LOCAL_AUTHORITY -->
## v0.05 Gate decision authority

Gateのfinal authorityはcanonical `999_gate_decision` である。

Phase Fはcurrent Gateのcanonical 999だけを読み、PASS / FAIL / BLOCKEDをroutingする。Phase FはNext Gate readinessを判定せず、新しいstate / transition / promotion artifactを書かない。
<!-- END MANAGED: V005_LOCAL_AUTHORITY -->

999 headerはRun ID/Gate/Trial/Gate decision/Fixed Trial Candidate SHA/Tested Repository State/Verification contract SHA/Authority record SHA/Blocker classification/Trial identity handlingを具体化する。Tested Repository Stateはexact tested Candidate、Authority record SHAはtest startの管理commit。上流依存はactive Trialの999と過去の実効grant、現在のprotected/guarantee pathsを照合する。独立Testのみ999を判定する。science runnerはraw evidenceのみ。既存FAIL・未検証はPASSと区別する。
