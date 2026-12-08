# ENH-E11 要件・設計整合性とTraceability review

Document class: Planning / Review Artifact
Status: AUTHOR_INITIAL_CROSSWALK / NOT_COMPLETE / NOT_INDEPENDENT_VERDICT

## 1. Scope and baseline

新Runの03/04・旧改訂版5群を候補として配置した。旧Source snapshotの6文書は現製品正本と一致。旧Archiveの09全17件の本文を読み、意味と新Workflowでの拘束粒度を以下に分類した。旧承認・再Freeze・S11を継承しない。旧headerがpendingでも後続Owner記録と照合する。以下はAuthor初期照合であり、個別条文/Schemaの全差分検証や独立判定ではない。

## 2. Amendment crosswalk

| 旧09 (固定Archive) | 意味 | 対応候補 | 新Run disposition | 07への保証 |
|---|---|---|---|---|
| [P01-001](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P01-001_Gate_Contract_Amendment.md) | Manifest evidence / descriptor 6 keys、実ContentRef join、pure/physical split | RD NFR-029/FR-201、IF23_42、DD30_62 | WHAT保護、内部factory型は委譲 | G01 contract + real Reader |
| [P01-002](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P01-002_Gate_Contract_Amendment.md) | SCI_NO_ADMISSIBLE_PAG singleton、技術error混同禁止 | RD10_17、IF23_42 | WHAT保護、真正producer延期はAcceptance優先 | synthetic envelopeと実誤分類拒否 |
| [P01-003](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P01-003_Gate_Contract_Amendment.md) | RFC8785 number context独立、旧修正再現 | NFR-029、LDD21_25、DD30_60 | WHAT保護、数値実装委譲 | 独立golden、context/roundtrip/digest |
| [P02-001](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P02-001_Gate_Contract_Amendment.md) | same run/hash/root/UID/inventory、trusted Policy再評価 | NFR-030/031、IF23_41/42、DD30_62 | WHAT保護 | FS/publication/Reader |
| [P02-002](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P02-002_Gate_Contract_Amendment.md) | private value structural equality、issuer/identity不要 | RD10_22/91、LDD21_23/40、IF23_41/42 | WHAT保護、型実装委譲 | 同値再構成positive、mismatch negative |
| [P02-003](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P02-003_Gate_Contract_Amendment.md) | typed diagnostics四key、exact join | RD10_17/91、IF23_42、internal schema | WHAT保護 | strict decode/physical readback |
| [P03-001](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P03-001_Gate_Contract_Amendment.md) | typed GraphProvenance、source/parent bytes、wire互換 | FR-186/196、LDD21_12、IF23_42、graph schema | 公開WHAT保護 | PAG/hash/source join |
| [P04-001](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P04-001_Gate_Contract_Amendment.md) | 全CI組合せ、適格性前置、未完了fail closed | AR-028、IF23_41、DD30_63 | 科学WHAT保護 | independent eligibility/oracle |
| [P04-002](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P04-002_Gate_Contract_Amendment.md) | 完全宣言カテゴリdomain、整数token/全support | IF23_41、P1-M06 design profile、DD30_63 | 科学/入力WHAT保護 | declared unobserved/support/coercion negatives |
| [P04-003](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P04-003_Gate_Contract_Amendment.md) | full-sample R、float64 kappa/residual/partial r | IF23_41、DD30_63、03 §3 | 科学WHAT保護 | independent boundary checks |
| [P04-004](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P04-004_Gate_Contract_Amendment.md) | 単一Local policy、Product bridge deferred | BD22、IF23_41、DD30_61/62/63 | 重要Architecture保護 | G01 legacy isolation/G10 bridge |
| [P05-001](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P05-001_Gate_Contract_Amendment.md) | Application依存逆転とactual manifest evidence | BD22、IF23_41、DD30_62 | WHAT保護、Factory/constructor HOW委譲 | no reverse dependency、actual descriptor join |
| [P05-002](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P05-002_Gate_Contract_Amendment.md) | prepublish abort、no foreign/final mutation | IF23_41、DD30_62 | WHAT保護、Port HOW委譲 | fault/lifecycle tests |
| [P05-003](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P05-003_Gate_Contract_Amendment.md) | 独立attempt/session binding | IF23_41、DD30_62 | WHAT保護、token class/内部署名HOW委譲 | same/cross attempt tests |
| [P05-004](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P05-004_Gate_Contract_Amendment.md) | 5旧CLI mappings+local entry、分類test限定例外 | IF23_40/41、NFR-036 | 公開WHAT保護、test expectation独立 | legacy regression/entry classification |
| [ACCEPTANCE-001](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-ACCEPTANCE-001_Gate_Contract_Amendment.md) | bridge G10、BK-positive/真正negative別Enhancement | IF23_41、DD30_61/62/63、03/04 | Owner採用Scope保持 | G01拒否/合成、G10 bridge |
| [T3-001](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-T3-001_Gate_Contract_Amendment.md) | C政策、IUT、4500 fresh attempts候補 | NFR-035、AR-044、03 §4 | 正式07未成立、独立検討 | G01科学AC、後続Gate一般化なし |

上記のinternal HOW委譲は既存公開wire/ABI・科学意味・重要依存方向・独立ACを緩和しない。旧内部型や署名はB案入力として参照する。正確な編集/保護範囲は各Pxxで明示する。

## 3. Requirement → design → Gate → acceptance plan

| Requirements | Design | Gate候補 | Acceptance claim / Evidence |
|---|---|---|---|
| FR-185/186/201/203, AR-028, NFR-029/030/031/032/036 | 21 Local ref/Graph; 22 Local authority; 23 Local v1; 30 local/DD | G01 | strict input/Graph/FCI eligible; atomic publish/readback; independent known PAG/quant science; legacy protection |
| FR-187/188, AR-029/030/043 | Identification proof/FD-A, estimand and lineage | G02 | Native/DoWhy truth/negative, FD-A estimation, no unauthorized estimation |
| FR-189–192, AR-031–033/044 | existing estimation/diagnostics and refutation/NC/sensitivity | G03 | known truth/bias/inference, negative/support/weight semantics |
| FR-193/194, AR-034/035 | CATE/DRIV adapters & typed results | G04 | distinct estimands, pointwise coverage/negative |
| FR-195,NFR-031 | bounded local row artifact / HTE diagnostics | G05 | privacy early deny, actual Parquet/Reader, support/calibration |
| FR-196, AR-036 | temporal Graph/Method profiles | G06 | lag and orientation fidelity, independent science |
| FR-197, AR-037 | DiD2×2/Event/ITS | G07 | known effect/assumptions/covariance, deferred staggered refusal |
| FR-198/199, AR-038–040 | RD/IV/LATE and AR set | G08 | local estimand/weak IV, exact set topology and reference |
| FR-200, AR-041 | SCM/SDID | G09 | donor design, point-only SCM, method-specific inference |
| FR-202/203, AR-042/043, NFR-036 | typed result/negative, immutable revision, legacy boundary | Cross-cutting / relevant Gate | independent result/status/lineage and compatibility according to actual scope |
| NFR-029/032/033/035/036, AR-044 | replay/registry/bridge | G10 | all accepted claims retained, unchanged closure reuse, cross-Gate integration and legacy |

## 4. Known residuals

1. 旧stockの過去approval/phase記載・内部署名と新Runの委譲粒度を区別する。本文内の実効意味を一意化し、規範的な参照先を実在させる。レビューへの旧相対参照はArchive provenanceとして扱い、必要なlinkを修正する。
2. 公開Schema/Method profileの依存閉包、全条文の一対一対応、Owner後発判断との不整合の残有無は未完。G01/commonを優先し、後続Gate個別詳細は必要時に完成。
3. 旧NFR-035/10_91のFWER記述とT3 C政策の適用範囲：G01のconjunction IUTと同時比較保証は異なる。新07正式化前にOwner採用範囲・独立推論評価・旧v1 exposureを明確化。その他Gateに一般化しない。
4. Architecture conditional reviewとS04の実効Gate DAG、実装Packageの依存境界を確定する。
5. 実環境（Python3.12/FS/Backend/独立Oracle/Runner）とformal science registrationは適切な段階の必須証拠。現在は未実行、旧実績をPASSにしない。

## 5. Current conclusion

上位契約の再構成候補は作成済み。G01/commonの個別契約整合性を進める。正式effective snapshot、06/07/Pxx Freeze、05実行grant、独立受入は未成立。新規の必須審査Gateを追加しない。

## 6. Additional baseline/ID and architecture checks

- Actual archived stock rows: FR-185–203 (19), NFR-029–036 (8), AR-028–044 (17), all 44 IDs found in expected RD files with no missing IDs in these ranges. This is ID coverage, not full semantic parity of every old requirement.
- Source trees compared: 30 source files new in old candidate vs release; zero modifications/removals to existing source blobs. Product baseline read-only inspection confirms new Local entry absent, old Product causal workflow and legacy policy present.
- [Architecture discovery](../40_operator_workflows/architecture_review/01_architecture_discovery.md), [ADR](../40_operator_workflows/architecture_review/02_target_architecture_decision_record.md), [Gate decomposition](../40_operator_workflows/architecture_review/03_gate_decomposition.md) capture current author review. Recommend old ten semantic Gates with P02 requiring completed P03, because Reader must consume GraphProvenance. No change to product/scientific acceptance boundary.
- All 17 AMD topics explicitly allocated to current 03/04 and future 06/Pxx/07. Remaining exact published schema/profile validation and affected stock/link reconciliation are to be resolved for G01 before freeze; do not infer a completed independent review.

## DEC-E11-V2-G01-01 (2026-12-08 JST)
New Run G01 C policy adopted by Owner; 02 records original decision. 03, RD10_91 and 07 now express the same G01-specific IUT exception; no other Method policy changed. Author-side analytical recalculation (SciPy binomial tail + one-sided Wilson z=1.6448536269514729, n=500) confirms EP PASS≥416, FAIL≤385; F PASS≤61, FAIL≥89; at design probabilities .90/.08 union-bound lower .9960429558054423. No formal or pilot outcomes generated. Old outcome exposure unknown; no cross-campaign claim. No second C policy approval required; exact freeze/grant separate.

## S06 — scoped author review (2026-12-09 JST)

This is an author review, not a new governance gate or independent PASS.

- Runtime tool source `Readiness.__init__` requires Self-containment=MUST and Information isolation=MUST in Pxx. Both absent in initial drafts; added. Exact Gate/Package names, mode, required package/Depends on and canonical path fields checked. No Workflow tool modification.
- All 9 protected G01 JSON Schema files read at 40e989e9: valid JSON parse and all $ref values local #/$defs only; no external schema dependencies. Structural schema and actual semantic joins must be verified separately; schema parse is not acceptance.
- Checked historical actual source import dependencies: publication/local_io used scientific/ports/artifacts; discovery/contracts used VerifiedContent and capability types. P02 now owns neutral artifact contract, P03 only pure Graph values, P04 owns capability-bound request/outcome and depends on P02. Prevents forward dependency and overlapping port-directory grants. Serial P01→P03→P02→P04→P05; no new Gate, no new scientific requirement.
- Instance template parity: all 14 tool files identical Git blobs to common issue26-v1. All 8 materialized prompt/guide files byte-equal to template text after fixed-variable substitution (31 disabled). Actual official CLI in Owner checkout/remote not run here; use entry readiness on actual clean synced branch. Do not require re-running the template's entire synthetic test suite as separate G01 acceptance.
- Dataset input format: archived real local execution and IF use verified Parquet (application/vnd.apache.parquet) + JSON Question/Design; added explicit input behavior to G01 contracts. Preserve no coercion, actual FD-byte identity, independent error/format checks. No public wire version change.
- A/B delegation: exact source file/directory ownership establishes integration/checkpoint surfaces, not fixed internal Class.Method. New developer tests partitioned by package; shared DD updates only assigned section, no immutable DD protection. Upper protected inputs currently include shared RD/LDD/BD and relevant IF and schemas; other later Gate specific 06/07/Oracle are not prerequisites. Unrelated later Method work should avoid rewriting frozen shared contracts; actual affected semantics changes require scoped re-evaluation.
- Actual source candidate not yet exists. Candidate identity includes all src/tests + pyproject.toml/uv.lock + listed G01 schemas; Guarantee paths include planned package surfaces, test roots, lock and selected legacy shared dependencies. Assembly and independent identity check must compare actual import/runtime closure. Unanticipated material dependency is contract/scope gap, not silent success.
- Legacy regression floor uses prior independent actual suite, excluding no test by default. No prior Candidate or result counts reused. Actual baseline failures/remaining protected assertions assessed by independent role. Current runtime environment and independent verification not available in this chat.
- Independent assets are frozen only after Owner exact approval; author-side reference/analytic review is not independent. Before formal science registration, independent role confirms DGP truth, scorer/decision correctness, exact fixtures, current environment/runner and campaign-specific inference. Actual T2/T3 remain unexecuted. Old exposure unknown, no cross-campaign guarantee.
### Proposed execution scope (not 05, not a grant)
| Package | Code/test scope | DD and reports |
|---|---|---|
| P01 | see exact allowed paths in assigned Pxx; tests/enhancement/enh_e11/g01/contract/ | assigned DD sections; two exact package reports |
| P03 | see exact allowed paths in assigned Pxx; tests/enhancement/enh_e11/g01/graph/ | assigned DD sections; two exact package reports |
| P02 | see exact allowed paths in assigned Pxx; tests/enhancement/enh_e11/g01/publication/ | assigned DD sections; two exact package reports |
| P04 | see exact allowed paths in assigned Pxx; tests/enhancement/enh_e11/g01/fci/ | assigned DD sections; two exact package reports |
| P05 | see exact allowed paths in assigned Pxx; tests/enhancement/enh_e11/g01/cli/ | assigned DD sections; two exact package reports |
Owner exact decision can freeze effective G01/common 03/04 and protected upper/schema closure, 06/07/all required Pxx, independent assets; authorize all five package grants for Trial01 with dependency enforcement and exact Pxx scopes. Assembly grant limited to docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/20_implementation_reports/G01/Trial01/E11-G01_01__implementation_completion.md; no source or package report changes. Test grant, if explicitly included, limited to docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/30_test_report/G01/Trial01/ (COMPLETION_REPORT policy; actual readiness requires fixed Candidate/all checkpoints); no formal science grant until separately registered exact Candidate and approved budget. All grants protect the required 06/07/Pxx/protected path closure and Owner decision record; actual 05 issued only after Owner exact approval. No 31 repair grant, no remediation, no other Gate. No code execution yet.

### Final author-side closure disposition
- Review of actual Manifest schema revealed schema_dispatch.identification was erroneously added in the intermediate draft. Corrected in 06/P01/07: identification belongs in lineage, not schema_dispatch; dispatch exactly four keys, review null, exact execution and descriptor joins. Public wire remains unchanged.
- G01/common contract candidate is prepared for one Owner exact approval. 03/04/06/Pxx/07 and explicitly listed protected paths resolve current G01 semantics; stock historical internal signatures/approval/phase annotations are design provenance, not additional grants or obligations. Other Gate detailed semantics are not reviewed/frozen by this action. No claim that all 345 stock files or all 41 Method designs are finalized.
- Actual grant issue and actual entry preflight necessarily follow exact Owner approval. Current planning artifacts contain no 05, no Trial Candidate, no runtime/FS/FCI validation, no independent verdict. Author static review only. Independent scientific evaluation, fixed Candidate closure, environment and formal registration are verification-stage obligations; they are not simulated entry gates.
- Proposed Owner decision includes G01/common contract Freeze and Trial01 P01–P05 + Assembly grants; optionally conditional independent Test grant on COMPLETION_REPORT. Formal science grant excluded. The approved SHA must be actual current exact commit, not this document's self-reference. No new C approval.
