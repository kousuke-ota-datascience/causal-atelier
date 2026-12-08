# ENH-E11 G01 P03 — PAG / Graph semantics and provenance

Document class: Primary Execution Contract (author-prepared; authority resolved exclusively by 05)
- Self-containment: MUST
- Information isolation: MUST
- Gate: G01
- Package: P03
- Parent 06 (traceability): 06_Ariadne_ENH-E11_G01_implementation_instruction.md
- P00 Plan (traceability): 06_G01_P00_work_package_plan.md
- Depends on: P01
- Protected inputs: docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/00_enhance_background/Revised_requirements_definition_documents/23_api_interface_design/schema_drafts/e11_local_graph_v1.schema.json, docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/00_enhance_background/03_requirements_revision.md, docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/00_enhance_background/04_design_revision.md
- Checkpoint paths: src/ariadne/causal/discovery/graph_evidence.py, src/ariadne/shared/graph_semantics.py, tests/enhancement/enh_e11/g01/graph

## Purpose and constraints
G01 is a new Local-only DISCOVER pipeline. Existing Product v2/Scientific Core behavior is protected; no new UI/API/Worker/DB integration, other Method or row output. Scientific target, wire, privacy, architecture, compatibility and independent acceptance are fixed constraints; no false success or fallback. Execution is permitted only by the actual active 05 grant and successful role readiness. This assigned contract is self-contained; protected inputs are identity/fact sources, not an instruction to read independent assets. Coding never reads 07 or independent expectations for implementation, never changes them.
## In scope / explicit boundaries
Source scope: src/ariadne/causal/discovery/graph_evidence.py, src/ariadne/shared/graph_semantics.py.
DD input/output candidates: docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/00_enhance_background/Revised_requirements_definition_documents/30_detailed_design/30_61_causal_domain_ports.md.
Developer-focused tests only in tests/enhancement/enh_e11/g01/graph/. Create focused tests in this directory (must exist at checkpoint). Actual command from repository root in locked Python3.12 environment: `uv run --locked python -m pytest -q tests/enhancement/enh_e11/g01/graph`. Record collect/run counts, commands and actual output. No skip/xfail of required checks. Other packages' code/checkpoints, upper protected docs/schema, independent test assets, legacy Product outside explicit P05 test exception, other Gate implementations, approvals and reports of other roles are outside scope. 
## Entry criteria
Actual new 05 active Trial/assigned package grant, clean synchronized branch, role readiness, all declared dependency checkpoints current (P01). No prior Run checkpoint accepted. The paths are planned package boundaries, not a prescribed class layout; changes to protected contracts or paths outside the actual grant require bounded Operator review.
## Required semantics
- Own pure Graph value/validator only; do not create capability-bound DiscoveryRequest or import physical content IO / FCI policy. P04 owns those request/outcome contracts after P02.
- Immutable e11-local-graph/1 wire exact keys schema_version,kind,version_id,parent_version_id,nodes,edges,temporal,provenance,content_hash. For G01 kind=PAG, Product version IDs null, temporal=null and lag=null. Node IDs unique and nonempty; exact verified Dataset observed names; edges source,target,source_mark,target_mark,lag with TAIL/ARROW/CIRCLE preserving every legal endpoint pair. Reject self/unknown/duplicate/reversed/invalid endpoint/kind/lag. Canonical orientation by deterministic ID ordering must simultaneously swap endpoint marks; no DAG cast, arbitrary direction, false latent certainty or effect identification.
- Graph provenance closed required fields method_id/backend/ci_test/assumptions/source_refs/parent_graph_ref. G01 method P1-M06, backend causal-learn, CI equals Study config, assumptions declarations not proved truth, source_refs exactly question/design/dataset ContentRefs (all five fields match verified Study refs), standalone parent_graph_ref=null. Local future successor uses immutable parent content proof, not invented Product ID. Non-null Product version_id or parent_version_id is rejected without DB lookup.
- Semantic content_hash = SHA256(JCS normalized whole Graph excluding content_hash); file-byte SHA of completed Graph with hash is distinct. Validate exact roundtrip, no mutable backend objects. Pure values and join predicates, no physical I/O in this package. P02 verifies actual bytes and provenance. Existing Product GraphVersionService is sole writer for Product versions; no Product modifications. Product edge field names endpoint_source/endpoint_target are distinct from local source_mark/target_mark; any pure reuse preserves old ABI.
## Focused checks / exit
Candidate-owned Graph unit/contract tests for all legal marks, reversed endpoints, duplicate/invalid nodes/edges/hash, strict nested provenance and wrong source refs/parent/null Product ID, distinct digests and roundtrip, compatibility of existing Product Graph validator. P03 supplies stable pure validation interface to P02 and P04, not scientific correctness verdict.
## Design delegation and execution
Component-specific A/B: existing DD inputs below are B candidates; choose A where not applicable, B where usable. Update only assigned sections / new internal design within specified component scope. Internal Class, private methods, Port/Factory/session representation and local refactoring are delegated; preserve exact public wire/ABI, scientific predicate, important dependency direction and other-package stable boundaries. DD update is not a scientific or authority record. Record design choice/reason/checks in canonical 20 reports. Local scope defect: resolve, test and continue when within grant; changed checkpoint/descendant validity is re-evaluated by Operator, preserve history. Scope/upper contract change or unknown impact stops for Owner. No implementation before 05 active grant. 
## Exact proposed allowed paths (Trial01)
- `src/ariadne/causal/discovery/graph_evidence.py`
- `src/ariadne/shared/graph_semantics.py`
- `tests/enhancement/enh_e11/g01/graph/`
- `docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/00_enhance_background/Revised_requirements_definition_documents/30_detailed_design/30_61_causal_domain_ports.md`
- `docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/20_implementation_reports/G01/Trial01/packages/E11-G01_01_P03__status.md`
- `docs/wiki/develop_memo/_work/20261208_ENH-E11_causal_lifecycle_cli_expansion_v2/20_implementation_reports/G01/Trial01/packages/E11-G01_01_P03_implementation_checkpoint_report.md`
Directory roots have trailing slash and permit internal implementation decisions within that root; exact file paths are bounded file surfaces, not fixed Class.Method definitions. Shared DD files may be updated only in assigned component sections; not checkpoint identity because later assigned sections may change. No other source/test edits. This list is a proposal for actual Owner grant in 05, not itself authorization.
## Reporting and stop
Run assigned focused checks in approved actual environment, record actual commands/results. Commit and fix full checkpoint; write canonical package status + checkpoint report with same SHA/Run/Gate/Trial/Package. PACKAGE_COMPLETE only when all obligations fulfilled; else PACKAGE_BLOCKED/INTERRUPTED. No Gate PASS, no next package without grant. Readiness before start and --check-from before push; no force push.
