# 40 Operator Workflows — issue26-v1

**Purpose:** how to execute roles and obtain evidence, not what product/AC means. Normative implementation remains assigned 06/Pxx/08; independent acceptance 07. Gate-local 05 gives effective authorization. 20/30 reports give actual state.

## 1. Entry workflow

Use versioned instance entry prompts under agent_entry_prompts/; fixed identity is instantiated once, Operator supplies Gate/Trial/Package where needed. All roles use tools/validate_agent_execution_readiness.py for preflight and --check-from before push. See [routing](agent_entry_prompts/README_40_agent_entry_prompts.md) and [readiness contract](preflight/AGENT_EXECUTION_READINESS.md). Readiness requires clean synchronized branch, correct identity and actual Owner grant/protected closure, dependencies and role evidence. No status-text workaround. Readiness is not Gate acceptance. Orchestration is read-only; independently executed roles retain responsibility.

## 2. Supporting workflows

- architecture_review/: conditional discovery/target review before protected upper design approval, not a normal runtime dependency.
- preflight/: environment/prerequisite checks. Missing required environment blocks judgment, not automatic product FAIL.
- BROWSER_E2E_GATE_POLICY.md: authoring / operational rules; 07 contains exact Gate-specific verification.
- controlled_runbook/: optional decomposition of complex authorized actions; does not create new authorization or Gate.
- tools/: canonical readiness, metadata, authority and evidence identity, instantiation, naming, regression tests. Use version matched instance copies.

## 3. Role / exception control

Normal single or package -> Assembly where applicable -> independent Test -> canonical 999. Formal FAIL uses explicit 08 next Trial; contract defect 09 and 80. Conditional 31 test-side repair is opt-in, limited to outside candidate/protected assets and canonical evidence, same Trial. Long science campaign uses --mode science with exact approved preregistration/candidate; independent runner produces evidence only. Operator preserves history and scope. Missing grant, ambiguous identity, unknown impact, untrusted record or missing independent environment -> BLOCKED.

## 4. Materialization and testing

Use root [HowToUse](../README_Appendix_HowToUse.md) for full instance command. Run python -m unittest -v under tools/ to reproduce developer fixtures. Actual Owner identity, independence, full closure, real environment and final release require separate validation. Do not instantiate obsolete E11 grants or old special routes automatically. Use path-derived README naming. Version candidate remains NOT_RELEASED until independent acceptance.
