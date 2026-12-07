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
