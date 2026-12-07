# {{ENHANCE_ID}} 設計書改定

> **Document class:** Planning / Decision Artifact  
> **Self-containment:** MUST for own subject — 当該artifactの結論・effective contentを本文内に持つ。


> **作成原則**: このartifactの結論・変更内容・判断理由は本文内に記載する。source document / issue / code等はprovenanceとして参照してよいが、「詳細は参照先を読むこと」で本文の意味を省略しない。


## 1. Source design documents
{{SOURCE_DESIGN_DOCS}}

## 2. Design delta
{{DESIGN_DELTA}}

## 3. Authority / ownership changes
{{AUTHORITY_CHANGES_OR_NONE}}

## 4. Runtime / data-flow changes
{{RUNTIME_DATAFLOW_CHANGES_OR_NONE}}

## 5. Persistence / migration changes
{{PERSISTENCE_MIGRATION_CHANGES_OR_NONE}}

## 6. Compatibility / rollout strategy
{{COMPATIBILITY_ROLLOUT}}

## 7. Temporary architecture / Transition Debt candidates
{{TRANSITION_DEBT_CANDIDATES_OR_NONE}}

## 8. Gate implications
{{GATE_IMPLICATIONS}}

## 9. Upper contract and delegated design boundary

科学的意味、機能要求、公開契約、重要なArchitecture責務・依存方向、Privacy、互換性、独立受入条件を固定対象とする。既存詳細設計に含まれる上位契約は適切な要件・基本設計・公開Interface契約またはGate primary contractへ移し、traceabilityを確認する。内部設計はCoding工程に委譲する。既存設計の有無はComponent単位で判断し、A（新規作成）/ B（利用・改訂）を共通工程で扱う。

| Component | Protected upper constraints and location | Existing DD input or NONE | Editable DD output path | Delegated scope |
|---|---|---|---|---|
| {{COMPONENT}} | {{CONSTRAINTS_AND_PATHS}} | {{DD_INPUT_OR_NONE}} | {{DD_OUTPUT}} | {{SCOPE}} |

Owner判断が必要な境界と独立検証の責務を具体化し、06/assigned Pxxと07に必要なeffective constraintsをそれぞれ自己完結的に反映する。
