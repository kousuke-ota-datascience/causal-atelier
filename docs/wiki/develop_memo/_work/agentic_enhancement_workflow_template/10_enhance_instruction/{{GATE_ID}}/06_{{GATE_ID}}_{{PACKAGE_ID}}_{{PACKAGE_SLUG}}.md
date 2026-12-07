# {{ENHANCE_ID}} {{GATE_ID}} {{PACKAGE_ID}} — {{PACKAGE_TITLE}}

**Document class:** Primary Execution Contract  
**Self-containment:** MUST
**Information isolation:** MUST

Assigned Coding Agentが本書だけでpackageのnormative execution responsibilityを理解できること。

- Gate: {{GATE_ID}}
- Trial: {{TRIAL_NO}}
- Package: {{PACKAGE_ID}}
- Parent 06 (traceability): {{PATH_06}}
- P00 Plan (traceability): {{PATH_P00}}
- Depends on: {{DEPENDENCIES_OR_NONE}}
- Status at issuance: READY_TO_EXECUTE / BLOCKED_BY_DEPENDENCY

## 1. Purpose
{{PURPOSE}}

## 2. Effective Gate constraints applicable to this package

このpackageが守るべきGate-level semanticsを、Parent 06 / P00を読まなくても実行判断できる粒度で記載する。

{{EFFECTIVE_GATE_CONSTRAINTS}}

## 3. In scope
{{IN_SCOPE}}

## 4. Explicitly out of scope
{{OUT_OF_SCOPE}}

## 5. Entry criteria / required evidence
{{ENTRY_CRITERIA}}

dependency checkpoint / source state等はfactとして外部参照してよい。Entry rule自体は本書内に記載する。

## 6. Required implementation
{{IMPLEMENTATION_INSTRUCTIONS}}


### Delegated detailed design — A/B common rule

Assigned implementation scopeのうち内部詳細設計はCoding Agentが作成・改訂する。Authorは対象Component、利用可能な既存詳細設計path（なければNONE）、作成・更新する設計書path、許容する変更範囲を本書内に具体化する: {{DELEGATED_DESIGN_SCOPE_AND_PATHS}}。

- 適用可能な既存設計なし: Aとして設計を作成する。適用可能な設計あり: Bとして利用・改訂する。Componentごとに混在可能。既存設計の不備は下記の委譲境界内で修正する。
- 科学的意味・機能要求・公開API/Schema・重要なArchitecture責務/依存方向・Privacy/安全性・互換性・独立受入条件は上位契約として維持する。
- 内部Class、非公開Interface、内部データ構造、Private Method、局所Refactoringは、上位契約を満たしassigned scope内であればAgentが決定する。
- 局所Blockingは観測事実、期待、再現、原因、影響を確認し、委譲内で修正・focused verification・記録して継続する。上位契約変更、影響不明、権限外、重大な科学・製品判断を要する場合は、論点・選択肢・根拠・影響を提示しOwner判断へ戻す。
- 実装完了前に詳細設計を実装と同期する。A/B選択、設計変更理由、影響、検証結果は既存20 reportに記録する。独立Oracle・期待値・閾値の変更は独立管理とし、Coding Agentの設計権限に含めない。

## 7. Focused verification

| Check | Command / method | Required result |
|---|---|---|
| {{CHECK}} | `{{COMMAND}}` | {{RESULT}} |

## 8. Protected contract / Transition Debt constraints
{{PROTECTED_AND_TD}}

## 9. Checkpoint / reporting rule

Package completion時:

1. implementation-affecting changeをcommitする。
2. implementation checkpoint full SHAを固定する。
3. `implementation_checkpoint_report`を作成する。
4. `*_in_progress.md`へexecution statusを記録する。
5. report-only commitが別ならcheckpoint SHAと区別する。

## 10. Package completion criteria
{{EXIT_CRITERIA}}

## 11. External reference policy

source / previous checkpoint / test output / provenanceは外部参照してよい。本書のimplementation rule、prohibited scope、completion criterionをParent 06 / P00へ委譲してはならない。

## 12. Stop rule

- package scope完了 -> `PACKAGE_COMPLETE`
- continuation不能 -> `PACKAGE_BLOCKED`
- Gate PASS / FAILは判定しない。
- next packageへ勝手に先行しない。
