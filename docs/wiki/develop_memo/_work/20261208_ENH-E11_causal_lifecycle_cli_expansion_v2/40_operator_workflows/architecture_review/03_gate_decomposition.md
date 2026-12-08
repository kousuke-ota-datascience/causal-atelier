# ENH-E11 v2 — Gate decomposition

Document class: Planning / architecture decomposition
Status: AUTHOR_PROPOSAL / no new Gate authorization

## 1. Decision basis

Gate = independently accepted semantic guarantee downstream may rely on. Package = bounded coding unit. Trial = fixed Candidate and independent decision. Reuse old Gate identifiers and accepted product/scientific scope where valid. Do not retain an order merely because of numbering.

## 2. Gate map and dependency DAG

| Gate | Semantic acceptance / protected result | Requires PASS | Scope |
|---|---|---|---|
| G01 | real Local DISCOVER pipeline: strict Study/ref/Graph, P1-M06 valid PAG, reproducible FCI, safe durable file+Reader, legacy protected | NONE | P1-M06 + common Local foundation |
| G02 | validated identification/eligibility and FD-A proof/estimate, correct refusal | G01 | P1-M01–05, M07 |
| G03 | average effect and diagnostic/refutation/sensitivity inference | G02 | P1-M08–20 |
| G04 | valid distinct CATE/DRIV targets and typed point/uncertainty result | G02,G03 | P2-M01–08 |
| G05 | HTE support/calibration and bounded private optional row artifacts | G04 | CATE/DRIV diagnostics, privacy, Parquet |
| G06 | time-lagged discovery/CPDAG/PAG scientific fidelity | G01 | P3-M01–03 |
| G07 | approved temporal quasi-experimental effects and inference | G01,G02 | P3-M04–06 (2×2 DiD only, STAGGERED deferred) |
| G08 | RD local effects and B0/B1 IV targets with valid AR confidence sets | G01,G02 | P3-M07–11 |
| G09 | donor-based counterfactual effects and SDID inference | G01 | P3-M12–13 |
| G10 | final replay/registry/closure, valid independent evidence for all 41, cross-gate integration and shared Product policy bridge | G01–G09 | final reproducibility and compatibility |

DAG: G01→G02,G06,G07,G08,G09; G02→G03,G04,G07,G08; G03→G04; G04→G05; G01–G09→G10. This retains old 06 dependency semantics rather than imposing numeric serial order; direct transitive edges retained for explicit reliance. Branch concurrency is not assumed: shared code/lock/schema and grant/checkout closure may require serial integration. G04 vs G05: point/inference validity and governed row-artifact/diagnostic delivery are independently meaningful. G07–09: different estimand/assumption and reference families; shared Design code alone does not justify combining. G10: cross-Method final guarantee rather than re-running every unchanged scientific test; per-Gate local manifest and science are still required.

## 3. G01 boundary review

A: keep complete Local DISCOVER + FCI in G01 (recommended). Real end-to-end guarantee includes both valid scientific graph and safe publication; no downstream acceptance of unvalidated discovery. C policy is expected to reduce trial burden (4,500 vs 54,000 attempts; not yet approved executable contract). One Candidate/999 and less integration re-testing.
B: split infrastructure vs FCI science into distinct Gates. Could release generic Local contracts earlier and enable G02/G06 etc before FCI quantitative completion. But requires separate independently meaningful infrastructure claim and fixture/reference, a new acceptance boundary and revised downstream dependencies. A synthetic graph alone cannot prove real FCI. Benefit is not yet established; extra grant/candidate/retest overhead. No current reason to change approved scope/acceptance chain. If real scientific runtime or dependency makes this economically justified later, ask Owner about altered downstream reliance; never equate foundation-only PASS to FCI PASS.

Working plan A preserves prior G01 semantic scope. P1-M06 uses BK=null and reserves synthetic negative only. Bridge remains assigned G10/P05. No early partial PASS from Package completion.

## 4. G01 execution partition (WORK_PACKAGE)

Retain five bounded packages and prior IDs, change dependency of P02 to require P03. Rationale: old P02 Reader was implemented before P03 typed GraphProvenance was fully specified; actual P03 amendment needed P02 Reader compatibility repair. A pure Graph validator can use ContentRef values without opening physical files; physical source verification belongs to P02. P04 consumes verified data values and neutral abstract artifact contracts supplied by P02, not arbitrary paths. P05 integrates the real paths.

| Package | Responsible guarantee | Depends on | Key focused checks |
|---|---|---|---|
| P01 | pure Study/ContentRef/codec/Manifest value and canonical identity | NONE | strict inputs, wire, golden bytes/hash, caller context independence |
| P03 | pure Graph semantics, typed provenance, PAG endpoints and digest | P01 | all endpoint pairs, source/parent refs, malformed/invalid graph refusal |
| P02 | actual TrustedRoot/ref I/O, publication/Reader and privacy | P01,P03 | real FS/atomic/no-clobber, graph-aware readback, same-attempt abort, independent Policy recheck |
| P04 | Local Method eligibility, FCI capability and output normalization | P01,P03,P02 | all CI eligibility, numeric/support negatives, pinned API, PAG mapping, non-null BK refusal; coding self-check only |
| P05 | actual Local Application/CLI composition and protected v2 entry | P02,P03,P04 | real CLI positive/negative, --check-only, exit classifications, stdout/privacy, legacy mapping |

P01→P03→P02→P04→P05. P02 owns neutral content/artifact contracts; capability-bound DiscoveryRequest belongs to P04, not pure P03. This follows the actual historical import dependency without requiring its internal types. P00 optional authoring plan, no new runtime source. P04 does not author independent Oracle/threshold. Package completion only checkpoint. Same-attempt lifecycle interface needs to support P05 from P02 design; P05 must not bypass P02 to patch storage. Within approved scope, affected checkpoint/descendant re-verification and limited repair use new Workflow, no automatic new Owner decision. Shared DD updates are section-bounded; protect published contracts separately. Freeze before candidate according to issue26-v1.

## 5. Subsequent action

Author G01 06 and required Pxx/07 under new template, with self-contained WHAT, code/test/DD scope, specific paths and complete protection closure. Confirm upper contract candidates and exact independent inputs; no later-Gate full Pxx prerequisites. Owner freeze/grant remains future. No scientific experiment authorization.
