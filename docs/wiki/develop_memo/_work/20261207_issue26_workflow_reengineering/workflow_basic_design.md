# S03 — Workflow basic design for implementation

## 1. Goal and effective status

Issue #26 target design. Supersedes the *design candidate* where more specific, not the active workflow until coherent template/tool migration and verification. No product changes, new G01 launch, scientific acceptance or Owner execution grant is implied. Existing E11 history stays unchanged. Work ID #26; no formal enhancement ID invented.

## 2. Normal and exception paths

Author: objective and scope → required architecture discovery → approved upper requirements/basic design/physical public contracts and effective snapshot → Gate boundary and mode → 06/07 + all required Pxx (if applicable) → targeted traceability/compatibility and independent acceptance-design review → Owner decision on exact protected content and execution scope. Complete Pxx before freeze. Pre-coding checks focus on contracts and independent acceptance design; actual implementation-dependent evidence may be due at final acceptance, explicitly recorded as required, never as PASS.

Operator may approve freeze and permitted roles in one decision (two distinct meanings remain explicit). If Owner approves freeze only, execution remains blocked. No new approval step merely for metadata, start/restart or already permitted assembly/test. Future conditional test permission may specify the candidate selected by valid Completion Report within same run/Gate/Trial. Formal long scientific campaign requires a preregistered protocol and explicit execution permission when risk/budget warrants; do not reinterpret coding permission as campaign permission.

Coding role: assigned scope, select A/B by design applicability, create/update internal DD, implement, focused checks, checkpoint; assembly only for Work Package mode. Single execution fixes Candidate directly. Independent role verifies fixed Candidate and current accepted 07; no automatic product/test repair or PASS. 999 final independent authority. Formal FAIL → next Trial 08 + scoped grant (reuse unmodified upper contracts); test-side BLOCKED → bounded same-Trial repair if enabled or operator-directed remedy; true contract defect → 09 and targeted amendment. Candidate-affecting repair after fixed candidate requires explicit disposition and a new candidate identity; never overwrite past evidence. Restart/interruption before candidate alone is not a new Trial.

## 3. Authority model (minimal existing-mechanism replacement)

| Question | Authority | Record update |
| --- | --- | --- |
| Upper protected meaning | approved effective snapshot + Gate-local primary contracts | Owner approves substantive change via 09 where applicable |
| What to code | 06 or assigned Pxx / effective 08 (remediation) | normative content only |
| What to independently verify | 07 and independent oracle/fixtures/expectations | independent change management + Owner |
| Is operation permitted | one canonical Gate authorization record, below | only Owner decision or operator recording actual Owner decision |
| Package done | canonical status report State: PACKAGE_COMPLETE plus checkpoint evidence | Coding |
| Candidate identity | canonical Completion Report READY_FOR_TEST + full fixed SHA | Assembly or single Coding |
| Gate accepted | canonical 999 tied to run, contract and Candidate | independent Test/Audit |
| Amendment history | 09 + existing 80 | append history; not an additional permission |
| Narrative / index / detail ledger | human/audit navigation | non-authoritative |

### 3.1. Chosen implementation representation

Use one generated, Gate-local machine-readable **05_gate_authority.json** at 10_enhance_instruction/Gxx/ (not a new workflow stage; filename 05 precedes 06/07 for locator clarity). It replaces scattered runtime approval-resolution memos, not an additional progress/control sheet. Keep historical Owner decision source by exact reference, not duplicate prose in prompts. No generic global state database, no second status summary, no new hash manifest. Current effective record is at one exact path; prior states retained by Git commit. Archive runs remain read-only; new instance has explicit immutable run ID (unique work root may identify it; E11 restart must use distinct root/run ID). Version and repository/branch identity are pinned in the instantiated prompt.

Proposed schema v1 (generated after actual approval, no FROZEN skeleton):

- schema_version, workflow_version, repository, branch, work_root, run_id, gate_id.
- approvals: keyed by immutable decision ID. Each contains exact Owner decision source, approval target scope, recorded time, and reviewed baseline full commit. Include explicit review result/evidence and outstanding mandatory final obligations where applicable; no implicit PASS.
- protected_sets: keyed by stable scope ID; each contains approval_id, source_commit (full SHA), canonical repository-relative paths/roots of protected content. Common upper contract, 06 + required Pxx, 07 + independent acceptance assets may be separate sets. Every required contract root and transitively normative dependency must be covered; use directory tree identity only when directory contains exclusively protected assets. Exclude flow evidence, editable DD, and approval record itself. Scope definitions from reviewed contracts, not untrusted Agent selection at runtime.
- grants: explicit role (single/package/assembly/test/repair/remediation/orchestrator and conditional science campaign), exact trial, package/remediation ID when applicable, approval_id, required protected_set IDs, allowed change paths/conditions, and candidate policy (none for normal coding; exact SHA or valid Completion Report for test; exact registration for campaign). Only one effective matching grant per execution identity; absent, ambiguous or revoked = BLOCKED. A single Owner decision may authorize multiple grants. No fallback to another run or older grant.
- supersession/revocation: remove revoked grant from current record or explicitly mark revoked; record actual decision source and retain old version in Git. Updating one grant does not implicitly extend others. A permission for formal FAIL remediation or test repair is not inferred from a general coding grant.

Full schema validation and CLI interfaces are S05 implementation detail. The protected set closure is reviewed at freeze; a mechanical tool can verify bytes and paths, not independently prove scientific completeness or interpret arbitrary prose. Whole-file protected identity changes conservatively invalidate dependent grant until the impact is reviewed; no automatic semantic equivalence from arbitrary whitespace edits.

### 3.2. Trust boundary

Git SHA is integrity/identity, not proof that the writer is the Owner. Approval record is produced by Owner/operator from actual authenticated Owner decision; Coding/Test Agent cannot self-authorize or change record. Operator validates provenance at grant issuance/change, retains exact evidence and protects authorization path by available role permissions. Runtime checks use this trusted record; do not require operator to retype approval every restart. When same credentials can edit both product and approvals, this is procedural segregation, not adversarial security. If cryptographic or enforced separation is required, use Owner-controlled protected source/ref or verified signature; do not claim current repository enforces it without evidence. Unknown/unverifiable grant provenance is a blocker. No new signing infrastructure as default.

### 3.3. Identity and validation algorithm

Extend existing validate_agent_execution_readiness.py, preserving format-tolerant metadata parser and path naming. All seven entry routes use one common validation implementation, no duplicate literal status decision. Resolve repository/branch/work root/run/version, exact Gate/Package/Trial and role; missing or malformed identity is blocking. Use actual clean worktree and synchronized expected branch, reject untrusted/untracked execution inputs. Read the current canonical 05 record; check identity, approval references, role/scope, required protected sets and declared dependencies. Use full source commit existence and ancestry; compare Git tree entries (path/type/mode/object ID, recursively via tree for protected directories) between source commit and actual evaluation commit; include additions/deletions/mode changes. No pathspec wildcards or ambiguous matching; reject missing paths, unsupported symlinks/submodule/external data without separately fixed evidence. Require candidate identity and clean detached candidate checkout where relevant; current administrative HEAD need not equal candidate. Validate the candidate's protected contents against applicable approval sets; compare current effective contracts separately, so stale candidate cannot use newer incompatible contract. Candidate and report commits remain distinct. Record evaluation commit, approval ID/version and target identities; recheck when returning results or changing candidate to avoid stale authorization use.

Control tool returns role-scoped readiness and reasons; for Coding, do not expose independent oracle/expected answers as normative context. Tool can check protected 07 identity without transferring its body to Coding. Pxx self-contained implementation constraints, upper protected rules explicitly mapped. No claim of physical read isolation if repository is shared. A tool success is readiness only, not product/Science/999 PASS.

### 3.4. Change impact table

| Change | Freeze/grant | Candidate/evidence |
| --- | --- | --- |
| status/checkpoint/evidence/approval recording only, protected sets unchanged | retain other valid grants | retain exact Candidate; no reAssembly |
| internal DD or production within authorized scope before Candidate | retain upper freeze | update checkpoint; fixed candidate not yet issued |
| production change after candidate | retain compatible upper grants only if repair in explicit scope | replacement candidate, affected evidence independently re-evaluate |
| 06/Pxx/upper protected semantics | invalidate grants referencing affected sets; 09 if already approved | assess implementation and dependency closure, reAssembly/retest as needed |
| 07/oracle/threshold | independent/Owner decision, invalidate affected validation and any Coding grant whose acceptance obligations change | same production Candidate possible; distinguish revised acceptance and historical verdict |
| unaffected set/evidence | retain on positive proof of dependency identity | no blanket rerun |
| unknown or ambiguous | stop affected execution | no PASS or downstream release |

For a downstream Gate, 999 PASS must refer to the effective upstream run, valid contract and candidate evidence, not only highest numbered Trial or latest timestamp. Any affected guarantee becomes pending until independently established. Record only residual change impact, no new global state sheet.

## 4. Delegated design

A/B is an input choice per component. Existing detailed design applicable → B (reuse/update); absent or inapplicable → A (create). Partial availability may mix in same Package. Upper contract protected: scientific estimand/assumptions/validity, functional requirements, public API/data/schema, important ownership/dependency/security/privacy, compatibility and independent AC. Internal implementation structure, private interface/method, internal data structure, local refactor/optimization delegated if above maintained. Identify protected clauses in former 30 detailed design before excluding editable DD from freeze; do not accidentally weaken public contract by file-level classification. Fix such clauses in 10/21/22/23 or assigned 06 with reviewed traceability. DD input is a specific path with subject, relevance and permitted edits; no arbitrary planning exploration. Update stock DD to describe actual design (class responsibilities, private interfaces, algorithms/state, persistence, testability) by Coding completion. Record A/B reason, changes and checks in existing 20 report, not in DD as flow status. Independent Reviewer checks design/implementation consistency and upper constraints. Authority beyond scope or impact unknown → stop, local evidence, choices, recommendation to Owner. No new approval for routine delegated design.

## 5. Verification design

07 maps guarantee → risk → evidence → layer → required independence → exact candidate/environment → decision rule. Unit / Component / Contract / real E2E / scientific repetition / formal acceptance selected by guarantee, not all mandatory. Retain browser policy and test lifecycle/layer placement; #11 migration separate. Baseline comparison and impact closure must justify scope. Raw results remain PASS/FAIL/NOT_RUN; disposition separately NEW_REGRESSION / PRE_EXISTING_FAILURE / ENVIRONMENT_BLOCKED / NOT_VERIFIED / OUT_OF_SCOPE. A same first assertion is insufficient for proving no new issue behind it; independently verify remaining protected invariants. Existing failure disposition needs criteria explicitly in 07 or Owner-approved bounded decision; required evidence missing blocks, true independent AC failure prevents acceptance. Independent role must not use coding self-check as its verdict.

Long execution: independent runner, durable ledger/log/exit/identity, unique attempt IDs, registered seed/conditions/denominator/failure accounting/stop/resume/resource limits, measured CPU/wall/RSS including overhead and uncertainty reserve. Agent plans and evaluates, not per-replicate controller. Interrupted run never accepted as complete. For reproducibility preserve registration, version/hash, environment and candidate; resume only on identity and ledger integrity; record missing/partial attempts according to preregistered rule. No new generic runner until need demonstrated. Cold/warm paired equivalence and distinct technical failure mechanism evidence prior to any substitution; do not alter E11 v1/v2 thresholds, repetitions, or scientific claim. WF-12/15 remain conditional, with independent evidence needed before adoption.

## 6. Migration and validation

S04/05 changes must be coherent: README root/Appendix/preflight/control structure, 00/04/05/30 DD, 06/07/Pxx/08/09, 20/30 canonical report metadata, all role prompts, instantiator, validator, metadata tests, manifest. Use existing templates and one helper instead of new parallel system. Pre-freeze order and header fixes already landed in 91fd77b under legacy readiness; existing runtime literal checks stay until unified replacement. No mixed new instance activation.

Required counterexamples: no/invalid grant with FROZEN label; valid grant with DRAFT label; management-only commit; protected blob/tree add/remove/mode; wrong run/branch/trial; ambiguous grant; missing transitive dependency; stale candidate; upstream stale PASS; invalid trial; duplicate report; A/B and protected design escalation; same-trial test repair vs product FAIL; independent scientific FAIL; runner exit/disconnect/resume and preregistered identity. Test actual git fixture repos and instantiated prompts, not only mocked labels. Independent verification must be separate from author tests. See initial design candidate cases. Use explicit operational validation of provenance/role independence, not fabricated Owner credentials.

## 7. Decisions made for implementation

Keep Gate/Package/Trial, 06/07/08/09, 20/30 and existing approval history; select one Gate authority file, no new aggregate state. Approval and authorization may be recorded by one Owner decision with explicit semantics; no automatic conversion of freeze to permission. New E11 run needs unique root/run ID. These choices are technical implementation design under Issue #26; not claims of additional Owner policy approval. Owner-controlled provenance availability and actual independent runner environment must be checked before release.