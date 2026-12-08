# Operator HowToUse — issue26-v1

**NOT_RELEASED until independent verification and release decision.** This guide describes operation of a new versioned instance, not migration of historic executions.

## 1. Instance preparation (once per Run)

Choose unique work root and Run ID, repository/branch and enhancement IDs. From repository root, use the manifest of the selected workflow version to copy **only active template files** into a new, nonexistent repository-relative work root. The template's own MANIFEST.json and historical _bkup/ are not instance inputs; keep them in the template. Use the intended Python environment (substitute python3 if that is its executable).

```bash
python - "$TEMPLATE_ROOT" "$WORK_ROOT" <<'PY'
import json
import shutil
import sys
from pathlib import Path

src, dst = map(Path, sys.argv[1:])
manifest = json.loads((src / 'MANIFEST.json').read_text(encoding='utf-8'))
dst.mkdir(parents=True, exist_ok=False)
for item in manifest['files']:
    rel = Path(item['path'])
    target = dst / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src / rel, target)
PY
```

Materialize Gate directories and required 00/10 contracts/reports as appropriate. Remove authoring-only skeletons not required for the instance; required execution contract semantic placeholders must be resolved. Preserve original history rather than editing old instance. After the selective copy, from repository root run:

```bash
python "$TEMPLATE_ROOT/40_operator_workflows/tools/instantiate_agent_entry_prompts.py" \
  --template-root "$TEMPLATE_ROOT" --work-root "$WORK_ROOT" \
  --project-name "$PROJECT_NAME" --enhance-id "$ENHANCE_ID" \
  --enhance-short-id "$ENHANCE_SHORT_ID" --branch-name "$BRANCH_NAME" \
  --remote-name "$REMOTE_NAME" --work-dir-name "$WORK_DIR_NAME" \
  --repository "$REPOSITORY" --run-id "$RUN_ID"
```

Use --enable-test-repair only if the instance needs conditional 31. The script materializes fixed variables and copies matching runtime tools; rejects unapproved overwrite/version mismatch. Runtime Gate/Trial/Package placeholders remain in entry prompts. Validate instantiated docs and actual paths/identity before freeze. Tool does not materialize all scientific/implementation contracts; author is responsible for their content and closure.

## 2. Gate authoring and approval

Complete 06/07/required Pxx before freeze; verify upper requirements/basic design, protected independent Oracle, test design and dependency. Record actual Owner decision and target full SHA. Generate 05_gate_authority.json per [schema and procedure](10_enhance_instruction/GATE_AUTHORITY_RECORD.md). The file contains active Trial, protection sets and explicit role grants, not progress. Commit and push from trusted operator context. Confirm actual approval source and protect authorization path. Grant issuance is not Gate PASS.

## 3. Invocation and resume

Human gives only:

```text
GATE_ID=G01
TRIAL_NO=01
PACKAGE_ID=P01  # only when package mode
```

and the corresponding instance entry prompt path in 40_operator_workflows/agent_entry_prompts/. See its [routing table](40_operator_workflows/agent_entry_prompts/README_40_agent_entry_prompts.md). Do not retype freeze SHA, prior checkpoint list, candidate or lengthy governance narrative; resolve from canonical records.

Every role runs the prompt's command, e.g.:

```bash
python "$WORK_ROOT/40_operator_workflows/tools/validate_agent_execution_readiness.py" \
  --work-root "$WORK_ROOT" --mode package --gate-id G01 --trial-no 01 --package-id P01
```

Only exit 0 / OVERALL: READY_FOR_AGENT_EXECUTION permits execution of the given role. Record returned current (START_SHA), candidate if present, approval ID and allowed_paths. If BLOCKED, use precise reason to locate required input/authority/evidence. No manual DRAFT/FROZEN edit or fallback. Resume same Trial and package where canonical status indicates interrupted/blocked and current grant remains valid.

## 4. Normal path

- Single Coding: 06 only; A/B detail design, implementation, coding verification, candidate and Completion.
- Work Package: Pxx only for normative implementation; dependency status/checkpoint fact. Each package completes own evidence; next eligible Pxx selected from declared DAG.
- Assembly: all required checkpoint evidence; Gate-wide self-check and regression; Fix Candidate and Completion. No implementation repair.
- Independent Test: verify exact Candidate in detached worktree against 07 with independent assets; write Test Items and 999 in administrative branch. No product/test/Oracle edits. Candidate and report SHA distinct.

Canonical paths under work root:

```text
10_enhance_instruction/Gxx/05_gate_authority.json
20_implementation_reports/Gxx/TrialNN/packages/SHORT-Gxx_NN_Pxx__status.md
20_implementation_reports/Gxx/TrialNN/packages/SHORT-Gxx_NN_Pxx_implementation_checkpoint_report.md
20_implementation_reports/Gxx/TrialNN/SHORT-Gxx_NN__implementation_completion.md
30_test_report/Gxx/TrialNN/ENHANCE_ID-Gxx_NN__999_gate_decision.md
```

Run ID + Gate + Trial in all reports; Package in package report. PACKAGE_COMPLETE requires both canonical status and checkpoint report, with identical full checkpoint SHA and completed state. Empty/unresolved or duplicate header declarations are blocked. Use exact metadata from template. Human-readable log/narrative is not an alternative canonical report.

## 5. Post-commit and terminal handling

Before push, after actual implementation/evidence commits, run same readiness command with --check-from START_SHA. WRITE_SCOPE_VERIFIED is mandatory; checks each execution commit and expected remote start. Preflight verifies exactly one fetch and one push URL, both for the declared repository. Push non-force and verify remote SHA. If concurrent remote changes or dirty tree, stop and re-evaluate, not force push. No new approval for unchanged protected scope. Do not mix admin changes with executing agent commits. If Owner adds a science registration grant during an independent session, preserve obtained evidence, synchronize and run test readiness again under the new management HEAD; original Candidate and unchanged contract remain fixed.

Read canonical 999 for PASS/FAIL/BLOCKED. PASS releases only verified guarantee and current upstream validity; next Gate runs its own readiness. FAIL: inspect whether 07/upper semantics correct; if yes author current next Trial 08, preserve failed evidence, Owner grants exact new Trial; if defect use 09/80 amendment. Direct 40 supports CONSOLIDATED + SINGLE_EXECUTION only. BLOCKED: localize true cause, resolve delegated problems or route authorized test-side external infrastructure repair (31 only opt-in + same Trial + grant). Missing environment is not product FAIL. Candidate/Oracle change requires explicit identity/change management. No automatic next Trial for interruption. Reuse evidence only when applicability independently verified.

### 5.1 Local checkpoint invalidation before candidate fixation

If a completed package's declared checkpoint surface or dependency becomes stale before Fixed Candidate, the Operator records the observed invalidation and affected closure in the canonical status report(s), changes affected State to PACKAGE_BLOCKED, retains the old checkpoint/report versions in Git, and reruns readiness in dependency order. Use existing active grants when correction/re-verification remains inside approved scope; no new Owner decision solely for the status update. A completed but affected successor may only need re-verification, not code changes: record the actual current commit containing the revised dependency as its new checkpoint and matching status/detail reports after required checks. Never claim completion solely from the new SHA. Unaffected packages remain complete. If the repair exceeds grants, changes protected contracts, or follows candidate fixation, stop and use the corresponding explicit amendment/new candidate route.

## 6. Long scientific run

Test Agent prepares 07-specific preregistration, independent oracle/environment and runner. Owner approves exact registration commit and science grant bound to Fixed Candidate. Run --mode science on administrative branch; start authorized independent process with pinned conditions, durable logs/ledger/exit/recovery. Do not hold an Agent session open as a per-attempt controller. Formal execution interruption/technical failures are treated by registered rules; no selective rerun or post-hoc threshold change. Science role emits raw results, not 999. Independent Test role evaluates full evidence and decides.

## 7. Operator obligations

Use trusted records and actual separate roles. Same credentials capable of modifying both approval and implementation are procedural segregation, not technical ACL. Protect Owner decision sources and validate closure/permissions at issuance. If independent Reviewer, required execution environment, scientific oracle or remote unavailable, report blocker truthfully. No product/Science/999 PASS from readiness or developer fixture tests. No separate global state sheet.

### Historical decision eligibility

Before using prior 999 as a routing source, verify its recorded Test preflight SHA, active Trial, effective Test grant, 07 and Candidate. PASS and FAIL require exact tested Candidate; BLOCKED can record NONE if execution never started. A later grant cannot legitimize a previously unauthorized verdict. The Test grant must include the canonical 999 path. For direct 08, verify historical FAIL both on entry and at new Candidate test, with unchanged 07. If the prior record fails identity/authority checks, stop and resolve the actual evidence defect; do not reinterpret the verdict or fabricate retrospective approval.
