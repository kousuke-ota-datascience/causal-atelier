# Authority identity check implementation candidate

State: NOT_RELEASED / NOT_CONNECTED_TO_RUNTIME. This directory is an implementation staging area, not an entry prompt, live approval, or second permanent workflow.

## Scope

The pure Python helper verifies role/run/Gate/Trial identity, explicit active grant, full Git commits, decision evidence locator, approved protected path/blob/tree/mode equality, required-root coverage, exact or caller-resolved completion candidate. It returns scope data or raises AuthorityError. Actual Owner identity authentication, required transitive closure derivation, worktree/remote checks, Completion/999 and checkpoint identity resolution, post-coding write-scope checks, role-specific evidence and protected grant editing are integration responsibilities. It must never be called with arbitrary agent-generated trusted inputs. Git integrity alone is not authorization authenticity. No real Owner record was created.

## Developer verification

Python 3.13.5 / Git 2.47.3. Local temporary Git repositories, command: python -m unittest -v. Nine tests executed; 9 PASS, 0 FAIL, 0 ERROR. Tested source SHA-256 447f1b17da9427af4a59cb31ed4393ad090dfab78c11644a5557cf2ed2142035; test SHA-256 4a3fc82e1310f317e7cc78a96fe6af2d101fe27695e66063dcc2afba58f4a1ce. Exact matching bytes committed. Synthetic approvals are fixture-only.

Cases: DRAFT with valid fixture grant and report-only descendant; FROZEN without grant; modified 07; added file in protected tree; wrong trial/run/package; duplicate grant; uncovered dependency; revoked grant; exact candidate mismatch. These are author-side component tests, not independent review or actual Enhancement execution.

## Remaining integration

- Normalize role-specific runtime identity, report schemas, required path derivation, canonical 05 record, all seven role entry prompts and existing readiness CLI. Conditional 31 route needs explicit enablement.
- Resolve current grant source and trusted provenance; no automatic migration of legacy DRAFT/FROZEN or archive approvals. Enforce permitted write scope and independent acceptance read/write boundaries.
- Validate actual Git clean checkout, repository/branch/work-root, protected evidence for upstream 999 and package checkpoints, and candidate identity before test execution. Completion-based candidate policy must not take an arbitrary caller SHA. Recheck before evidence publication.
- Expand malformed JSON, invalid paths, mode/deletion, symlink, science registration and all role integration cases. Validate design A/B, regressions, runner and recovery separately.
- Move tested helper to existing workflow tools only at coherent migration. Remove staging duplicates at finalization. Legacy readiness remains unchanged pending integration.

## Evidence and write scope extension

Canonical report resolution, Run/Gate/Trial/Package identity, checkpoint/candidate ancestry, upstream 999-to-Completion candidate equality, exact verification contract content, protected guarantee-root identity, tracked write scope delta are implemented as separate pure helpers. Proposed canonical 999 filename uses the existing independent test entry prompt's hyphen/double-underscore form. Header schema uses Run ID, Gate, Trial, State (package), Implementation checkpoint SHA, Status (completion), Fixed Trial Candidate SHA, Gate decision (999), Tested Repository State, Verification contract SHA. Existing report templates and prompts are not yet migrated. Caller must derive effective upstream Trial, trusted independent provenance and guarantee closure; arbitrary caller-selected PASS is not sufficient. Scope checks are post-commit tracked-delta checks, not sandbox permissions or protection of an unclean worktree.

Developer verification: python -m unittest -v, 15 tests total (9 authority + 6 evidence), 15 PASS. Evidence source SHA-256 2df623272d302c455f2c69eaa5c95b1e683a82cf815e57bd213e2442967d7e68; evidence tests SHA-256 c0d0d6f7613a608402c8841b874c957f331961388a28e13ea4ad3e38b25ca3be. Exact matching locally tested bytes committed. Cases: canonical resolution, wrong Run, duplicate header, stale contract PASS, stale candidate PASS, permitted report delta vs disallowed source delta and guarantee invalidation. Integration, independent acceptance, malformed-input robustness and runner tests remain outstanding.

## Integrated readiness developer verification

The authority/evidence modules are now connected to a role-aware replacement for the existing readiness CLI in this staging directory. The two new files were verified byte-for-byte by comparing actual Git blob SHA to locally tested file identities:
- validate_agent_execution_readiness.py: blob 834ecfe055b4d0d6bd41100f46ad660063b4bcf2, SHA-256 6819df5be77b5b45854dc9fc2e92798ec6d533d460b15b13a9a07680bc78261e.
- test_readiness_integration.py: blob 224171fe53d704f09e756bf71f1facede56138bf, SHA-256 4c6a53cc36cc9a418af909a5330d4ab2b8434aaafeb96c6326e29121bbd1538d.
- Local dependency workflow_metadata.py is exactly the existing template Git blob de1a184c1c488ac653a4ae4d100f3c8ff0db0bd4, not a new grammar.

Python 3.13.5 / Git 2.47.3. Command python -m unittest -v in the temporary staging directory: 30 tests, 30 PASS, 0 FAIL, 0 ERROR (5.610 s). Real temporary Git repositories; only GitHub remote URL/ref responses were mocked in the CLI test, not Git content/tree/checkpoint/ancestry operations. Synthetic Owner decisions only.

New tests: package routing and dependency completion; absent grant; stale checkpoint; candidate and report-only HEAD; upstream PASS including retained acceptance after grant revocation; explicit acceptance revocation; new Trial invalidates previous PASS; science FAIL blocks downstream; conditional same-Trial repair; post-commit scope; wrong Trial/package/mode; protected write grant rejection; consolidated formal FAIL remediation; science registration bound to approval target; CLI preflight and post-commit scope including dirty tree.

New schema requirements: active_trial and acceptance_revoked on the Gate record, Protected inputs in 06/07/Pxx, Candidate paths in 06, Checkpoint paths in Pxx, Guarantee paths in 07, Authority record SHA in 999. The active Trial identifies the current verification transaction, not a mutable aggregate progress status. A completed 999 uses historical test grant at its actual authority commit; closing a test grant alone does not revoke a previously established guarantee. A real change to protected contract or guarantee paths, explicit revocation or a new active Trial blocks reliance. Candidate surface identity is checked before independent verification. Repair grants are narrower than former 31: only outside the candidate and protected contract/acceptance surfaces; changing candidate tests or oracle needs explicit new identity or contract amendment.

Scope remains procedural, not an ACL or cryptographic signature. Caller/Owner must ensure reviewed dependency closure, provenance and appropriate write allowlist. Real GitHub checkout test, prompt/record materialization, independent review, scientific runner and final release remain pending.

## Final integrated template revision

The helper, readiness CLI, and tests are now in ../../agentic_enhancement_workflow_template/40_operator_workflows/tools/. Historical staged sources are preserved at commits 7b33fc2, ba09e28, ea3957f. Hardened scope checks inspect every execution commit (including reverted out-of-scope edits); reject nonlinear execution history, package writes to other package/candidate evidence, assembly writes to package evidence, science writes to 999. Actual tested blobs: workflow_evidence.py 6c533ffb51ffdf23300562bd51d2c300fe75a97c; validator d9222d471941c42f7573bb0128257d2de637bd1d; integration tests 80b2800d5e327a8faa9532380ffa5fce3d4c9960. Materializer 9ff5a88fb5deb9c8db160c229e5fdf229480109d; materialization tests 2418c3e0282f27a9afc5c7ad5c3b3e20a73f392c. Python 3.13.5 / Git 2.47.3 command python -m unittest -q: 38 tests PASS (6.029 s), no failures/errors. Includes role-aware 18 integration tests and 5 materialization tests; synthetic fixtures, actual Git repo content, mock GitHub remote responses for CLI; not actual full instance/remote test. Existing workflow_metadata.py unchanged and matched exact Git blob. New schema and prompts aligned. Root guides NOT_RELEASED. Independent verification and release pending. No actual Owner grant created. Run history and archive preserved.
