# {{ENHANCE_ID}} 要件・設計整合性およびトレーサビリティ確認

> **Document class:** Planning / Decision Artifact  
> **Self-containment:** MUST for own subject — 当該artifactの結論・effective contentを本文内に持つ。


> **作成原則**: このartifactの結論・変更内容・判断理由は本文内に記載する。source document / issue / code等はprovenanceとして参照してよいが、「詳細は参照先を読むこと」で本文の意味を省略しない。


## 1. Traceability matrix
| Requirement / Invariant | Design realization | Gate | Acceptance Criterion |
|---|---|---|---|
| {{REQ_OR_INV}} | {{DESIGN}} | {{GATE_ID}} | {{AC_ID_OR_TEXT}} |

## 2. Consistency checks
- Requirement vs design: PASS / FAIL
- Design vs Gate decomposition: PASS / FAIL
- Gate boundaries mutually coherent: PASS / FAIL
- Transition Debt exits defined: PASS / FAIL / N/A
- Public API/Schema, migration and protected passed-Gate compatibility: PASS / FAIL / N/A
- Scientific meaning, assumptions, independent AC and Oracle/expected-value authority consistency: PASS / FAIL / N/A
- Delegated internal DD boundary and editable paths; protected upper rules extracted from existing DD: PASS / FAIL
- All required 06/07/Pxx and transitive protected/candidate/checkpoint/guarantee path closure reviewed: PASS / FAIL
- Package/Gate dependency graph and mode consistency: PASS / FAIL

各checkについて対象path/full commit、review根拠、判断理由、必要修正を記載する。実装依存の実測・独立科学試験は未実施をPASSとせず07/999のmandatory obligationに残す。事前判定可能な未解決上位契約矛盾・互換性・権限・AC不備はfreeze前に解消する。05 review自体はGate-local 05 authority recordやexecution grantではない。

## 3. Unresolved issues
{{UNRESOLVED_OR_NONE}}

## 4. Conclusion
{{CONCLUSION}}
