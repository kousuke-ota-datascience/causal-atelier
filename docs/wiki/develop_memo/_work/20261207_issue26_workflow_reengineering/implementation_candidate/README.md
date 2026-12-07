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