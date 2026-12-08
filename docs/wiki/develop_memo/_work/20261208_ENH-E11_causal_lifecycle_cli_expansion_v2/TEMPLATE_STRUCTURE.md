# Template Structure — issue26-v1

```text
agentic_enhancement_workflow_template/
  README.md
  README_Appendix_HowToUse.md
  README_NAMING_CONVENTION.md
  TEMPLATE_STRUCTURE.md
  MANIFEST.json
  00_enhance_background/
    README_00.md
    01_enhancement_concept_and_requirement_revision_plan.md
    02_enhancement_concept_approval_record.md
    03_requirements_revision.md
    04_design_revision.md
    05_requirements_design_consistency_and_traceability_review.md
    80_contract_amendment_log.md
    Revised_requirements_definition_documents/
      10 / 21 / 22 / 23 / 30 design and requirement templates
  10_enhance_instruction/
    README_10.md
    GATE_AUTHORITY_RECORD.md
    {{GATE_ID}}/
      README_10_GATE_ID.md
      05_gate_authority.example.json
      06_*_implementation_instruction.md
      06_Gxx_P00_work_package_plan.md             # optional
      06_Gxx_Pxx_*.md                            # required in WORK_PACKAGE
      07_*_test_instruction.md
      08_*_Remediation_Instruction.md            # formal FAIL
      08_Gxx_Rxx_*.md                            # authoring option; not direct route
      09_*_Gate_Contract_Amendment.md
  20_implementation_reports/
    README_20.md
    TEMPLATE_implementation_checkpoint_report.md
    TEMPLATE_package_execution_status_report.md
    TEMPLATE_implementation_completion_report.md
    TEMPLATE_implementation_report_detail.md
    {{GATE_ID}}/Trial{{TRIAL_NO}}/packages/
  30_test_report/
    README_30.md
    TEMPLATE_test_item_report.md
    TEMPLATE_gate_decision_report.md
    {{GATE_ID}}/Trial{{TRIAL_NO}}/
  40_operator_workflows/
    README_40.md
    BROWSER_E2E_GATE_POLICY.md
    agent_entry_prompts/                         # 10 single/package, 20,30,31 conditional,40,50
    architecture_review/
    preflight/
    controlled_runbook/
    tools/
      instantiate_agent_entry_prompts.py
      validate_agent_execution_readiness.py
      workflow_metadata.py
      gate_authority.py
      workflow_evidence.py
      readme_naming.py
      test_*.py
  90_change_history/
```

## Instance-generated canonical evidence

```text
10_enhance_instruction/Gxx/05_gate_authority.json
20_implementation_reports/Gxx/TrialNN/packages/SHORT-Gxx_NN_Pxx__status.md
20_implementation_reports/Gxx/TrialNN/packages/SHORT-Gxx_NN_Pxx_implementation_checkpoint_report.md
20_implementation_reports/Gxx/TrialNN/SHORT-Gxx_NN__implementation_completion.md
30_test_report/Gxx/TrialNN/ENHANCE_ID-Gxx_NN__TEST_ITEM_ID_*.md
30_test_report/Gxx/TrialNN/ENHANCE_ID-Gxx_NN__999_gate_decision.md
```

05 example is non-executable; operator creates actual record after Owner decision. All nested READMEs use path-derived filename; root only README.md. 05 identifies protected scope/grants/active Trial, 06/07/Pxx identify normative constraints, 20/30 actual evidence. Package checkpoint != Candidate != Gate PASS. P00 and review index are optional authoring/audit. No mutable aggregate status sheet. Existing history stays in Git. Manifest describes the template, not the instantiated run. 31 is excluded by default on instance materialization; science mode belongs to independent verification. Direct 40 uses consolidated single; other remediation decompositions need a specifically established route.
