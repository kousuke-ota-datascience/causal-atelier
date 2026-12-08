# ENH-E11 — 改訂要件・設計候補

Status: REUSE_CANDIDATE / NOT_YET_APPROVED_EFFECTIVE_SNAPSHOT. 新Runのauthoring入力。旧Runの実効契約・承認・試験結果を転用しない。

## 1. 文書の役割

製品正本の6文書は旧改訂前source snapshotと同一blobであるため、旧改訂版を新Runの作業候補に配置した。既存105分冊を維持し、平坦な5種類の空テンプレートは除去する。製品コンセプトは旧snapshotと同じ。既存製品の正本は改変しない。

| 文書群 | files | New Run disposition |
|---|---:|---|
| [10_requirements_definition](10_requirements_definition/) | 22 | 上位契約候補。後発判断と整合確認 |
| [21_logical_data_design](21_logical_data_design/) | 17 | 上位契約候補。後発判断と整合確認 |
| [22_product_basic_design](22_product_basic_design/) | 18 | 上位契約候補。後発判断と整合確認 |
| [23_api_interface_design](23_api_interface_design/) | 260 | 公開IFと内部Port/Schema候補を分離。239 schema_drafts含む |
| [30_detailed_design](30_detailed_design/) | 27 | 内部詳細設計A/B候補。保護される意味は03/04/06/07へ明示 |
| total | 344 | 105 Markdown stock + 239 schema-related files; one JCS independent vector file moved to G01 test-side assets |

## 2. Effective content の確立方法

- [03](../03_requirements_revision.md)の要件差分、[04](../04_design_revision.md)の境界、[05](../05_requirements_design_consistency_and_traceability_review.md)の照合結果と整合するよう候補を修正する。現時点で全条文の新Run審査済みとはしない。
- 過去の契約変更は意味だけを継承候補とする。各旧文書中のDRAFT/FROZEN/Owner pending/S09/S10/S11等は旧Runの履歴であり、新Runの承認ではない。
- 23層の公開CLI/JSON Schema、既存Product ABI、外部観測可能な結果・エラー、科学的意味・数値適格性、重要Architecture、Privacyを保護候補とする。内部Port署名、Class構成、Factory/Session実現方式は04の委譲境界に従い評価する。
- 30層はCoding Agentが担当ComponentでA/B選択する設計入力。内部Class.Methodの指定を自動的にfreezeしない。上位契約・独立ACは変更不可。委譲先と保護範囲は各06/Pxxで具体化する。
- schema_drafts内の旧G01別名profileは歴史的参照互換のみ。P1-M06専用profileをdispatchする。factored Method profileは後続Gateの設計入力。Schema draftの存在を実装/科学PASSとしない。保護対象を決める際、必要なtransitive refsを含める。
- review/working_notes/_source_snapshots は旧Archiveで参照する。旧レビューへの相対リンクは移行前のsource pathを指す場合があり、provenanceは以下の固定Archive SHAで解決する。新Runで使う規範的参照の到達性はFreeze前に照合する。

## 3. 参照元と個別索引

- [製品正本 (baseline)](https://github.com/kousuke-ota-datascience/causal-atelier/tree/a87334ba9736a2e039bdcb47f4b3ca476da1f7f5/docs/wiki/requirement_definition)
- [旧改訂版の全索引](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/README_00_Revised_requirements_definition_documents.md)
- [旧改訂版全体](https://github.com/kousuke-ota-datascience/causal-atelier/tree/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents)
- [新Workflow](https://github.com/kousuke-ota-datascience/causal-atelier/tree/a87334ba9736a2e039bdcb47f4b3ca476da1f7f5/docs/wiki/develop_memo/_work/agentic_enhancement_workflow_template)

### 10_requirements_definition

- [10_00_overall_RD.md](10_requirements_definition/10_00_overall_RD.md)
- [10_01_business_capabilities.md](10_requirements_definition/10_01_business_capabilities.md)
- [10_02_use_cases_e2e.md](10_requirements_definition/10_02_use_cases_e2e.md)
- [10_10_fr_project_context_data.md](10_requirements_definition/10_10_fr_project_context_data.md)
- [10_11_fr_exploratory.md](10_requirements_definition/10_11_fr_exploratory.md)
- [10_12_fr_predictive.md](10_requirements_definition/10_12_fr_predictive.md)
- [10_13_fr_causal.md](10_requirements_definition/10_13_fr_causal.md)
- [10_14_fr_workflow_execution.md](10_requirements_definition/10_14_fr_workflow_execution.md)
- [10_15_fr_results_lineage.md](10_requirements_definition/10_15_fr_results_lineage.md)
- [10_16_fr_navigation_ui.md](10_requirements_definition/10_16_fr_navigation_ui.md)
- [10_17_fr_api_cli.md](10_requirements_definition/10_17_fr_api_cli.md)
- [10_18_fr_security_operations.md](10_requirements_definition/10_18_fr_security_operations.md)
- [10_20_nfr_reproducibility.md](10_requirements_definition/10_20_nfr_reproducibility.md)
- [10_21_nfr_reliability_performance.md](10_requirements_definition/10_21_nfr_reliability_performance.md)
- [10_22_nfr_security_compatibility.md](10_requirements_definition/10_22_nfr_security_compatibility.md)
- [10_30_ar_scientific_integrity.md](10_requirements_definition/10_30_ar_scientific_integrity.md)
- [10_31_ar_estimand_inference.md](10_requirements_definition/10_31_ar_estimand_inference.md)
- [10_32_scientific_method_scope.md](10_requirements_definition/10_32_scientific_method_scope.md)
- [10_40_state_lifecycle.md](10_requirements_definition/10_40_state_lifecycle.md)
- [10_50_authorization_retention.md](10_requirements_definition/10_50_authorization_retention.md)
- [10_90_scope_exclusions.md](10_requirements_definition/10_90_scope_exclusions.md)
- [10_91_acceptance_conditions.md](10_requirements_definition/10_91_acceptance_conditions.md)

### 21_logical_data_design

- [21_00_overall_LDD.md](21_logical_data_design/21_00_overall_LDD.md)
- [21_01_entity_relationships.md](21_logical_data_design/21_01_entity_relationships.md)
- [21_10_entity_project_context.md](21_logical_data_design/21_10_entity_project_context.md)
- [21_11_entity_dataset_view.md](21_logical_data_design/21_11_entity_dataset_view.md)
- [21_12_entity_specification_graph.md](21_logical_data_design/21_12_entity_specification_graph.md)
- [21_13_entity_execution.md](21_logical_data_design/21_13_entity_execution.md)
- [21_14_entity_result_artifact_lineage.md](21_logical_data_design/21_14_entity_result_artifact_lineage.md)
- [21_15_entity_membership_workspace.md](21_logical_data_design/21_15_entity_membership_workspace.md)
- [21_20_value_domain_identifiers.md](21_logical_data_design/21_20_value_domain_identifiers.md)
- [21_21_value_navigation_context.md](21_logical_data_design/21_21_value_navigation_context.md)
- [21_22_value_analysis_specifications.md](21_logical_data_design/21_22_value_analysis_specifications.md)
- [21_23_value_execution_snapshot.md](21_logical_data_design/21_23_value_execution_snapshot.md)
- [21_24_value_comparison_lineage.md](21_logical_data_design/21_24_value_comparison_lineage.md)
- [21_25_value_canonicalization.md](21_logical_data_design/21_25_value_canonicalization.md)
- [21_30_state_models.md](21_logical_data_design/21_30_state_models.md)
- [21_40_integrity_constraints.md](21_logical_data_design/21_40_integrity_constraints.md)
- [21_41_scientific_data_constraints.md](21_logical_data_design/21_41_scientific_data_constraints.md)

### 22_product_basic_design

- [22_00_overall_BD.md](22_product_basic_design/22_00_overall_BD.md)
- [22_01_information_architecture.md](22_product_basic_design/22_01_information_architecture.md)
- [22_02_web_operation.md](22_product_basic_design/22_02_web_operation.md)
- [22_03_navigation_application.md](22_product_basic_design/22_03_navigation_application.md)
- [22_04_workflow_core.md](22_product_basic_design/22_04_workflow_core.md)
- [22_05_family_exploratory.md](22_product_basic_design/22_05_family_exploratory.md)
- [22_06_family_causal.md](22_product_basic_design/22_06_family_causal.md)
- [22_07_family_predictive.md](22_product_basic_design/22_07_family_predictive.md)
- [22_08_validation_architecture.md](22_product_basic_design/22_08_validation_architecture.md)
- [22_09_results_artifacts_lineage.md](22_product_basic_design/22_09_results_artifacts_lineage.md)
- [22_10_comparison.md](22_product_basic_design/22_10_comparison.md)
- [22_11_frontend_state.md](22_product_basic_design/22_11_frontend_state.md)
- [22_12_security.md](22_product_basic_design/22_12_security.md)
- [22_13_deployment.md](22_product_basic_design/22_13_deployment.md)
- [22_14_failure_model.md](22_product_basic_design/22_14_failure_model.md)
- [22_15_schema_dependency.md](22_product_basic_design/22_15_schema_dependency.md)
- [22_16_test_architecture.md](22_product_basic_design/22_16_test_architecture.md)
- [22_17_stage_contents.md](22_product_basic_design/22_17_stage_contents.md)

### 23_api_interface_design

- [23_00_overall_IF.md](23_api_interface_design/23_00_overall_IF.md)
- [23_01_common_conventions.md](23_api_interface_design/23_01_common_conventions.md)
- [23_10_api_project_context.md](23_api_interface_design/23_10_api_project_context.md)
- [23_11_api_dataset_view.md](23_api_interface_design/23_11_api_dataset_view.md)
- [23_12_api_analysis_specification.md](23_api_interface_design/23_12_api_analysis_specification.md)
- [23_13_api_exploratory.md](23_api_interface_design/23_13_api_exploratory.md)
- [23_14_api_causal.md](23_api_interface_design/23_14_api_causal.md)
- [23_15_api_predictive.md](23_api_interface_design/23_15_api_predictive.md)
- [23_16_api_execution.md](23_api_interface_design/23_16_api_execution.md)
- [23_17_api_result_comparison_lineage.md](23_api_interface_design/23_17_api_result_comparison_lineage.md)
- [23_18_api_annotation_artifact.md](23_api_interface_design/23_18_api_annotation_artifact.md)
- [23_19_api_frontend_support.md](23_api_interface_design/23_19_api_frontend_support.md)
- [23_20_browser_navigation.md](23_api_interface_design/23_20_browser_navigation.md)
- [23_30_worker_runtime.md](23_api_interface_design/23_30_worker_runtime.md)
- [23_40_cli_library.md](23_api_interface_design/23_40_cli_library.md)
- [23_41_cli_scientific_ports.md](23_api_interface_design/23_41_cli_scientific_ports.md)
- [23_42_local_result_manifest_artifact.md](23_api_interface_design/23_42_local_result_manifest_artifact.md)
- [23_50_error_contract.md](23_api_interface_design/23_50_error_contract.md)
- [23_51_idempotency_contract.md](23_api_interface_design/23_51_idempotency_contract.md)
- [23_52_versioning_compatibility.md](23_api_interface_design/23_52_versioning_compatibility.md)
- [23_90_interface_verification.md](23_api_interface_design/23_90_interface_verification.md)
- [Schema draft collection](23_api_interface_design/schema_drafts/)

### 30_detailed_design

- [30_00_overall_DD.md](30_detailed_design/30_00_overall_DD.md)
- [30_01_class_design_template.md](30_detailed_design/30_01_class_design_template.md)
- [30_10_domain_resources.md](30_detailed_design/30_10_domain_resources.md)
- [30_11_schema_canonicalization.md](30_detailed_design/30_11_schema_canonicalization.md)
- [30_12_context_analysis_view.md](30_detailed_design/30_12_context_analysis_view.md)
- [30_20_planning_validation.md](30_detailed_design/30_20_planning_validation.md)
- [30_21_execution_runtime.md](30_detailed_design/30_21_execution_runtime.md)
- [30_30_exploratory.md](30_detailed_design/30_30_exploratory.md)
- [30_31_causal_setup_discovery.md](30_detailed_design/30_31_causal_setup_discovery.md)
- [30_32_causal_identification.md](30_detailed_design/30_32_causal_identification.md)
- [30_33_causal_estimation_effects.md](30_detailed_design/30_33_causal_estimation_effects.md)
- [30_34_causal_diagnostics_sensitivity.md](30_detailed_design/30_34_causal_diagnostics_sensitivity.md)
- [30_35_predictive_training.md](30_detailed_design/30_35_predictive_training.md)
- [30_36_predictive_explanation.md](30_detailed_design/30_36_predictive_explanation.md)
- [30_37_predictive_model_management.md](30_detailed_design/30_37_predictive_model_management.md)
- [30_40_project_workspace.md](30_detailed_design/30_40_project_workspace.md)
- [30_41_navigation_routing.md](30_detailed_design/30_41_navigation_routing.md)
- [30_42_results_lineage.md](30_detailed_design/30_42_results_lineage.md)
- [30_43_operation_availability.md](30_detailed_design/30_43_operation_availability.md)
- [30_50_persistence_artifacts.md](30_detailed_design/30_50_persistence_artifacts.md)
- [30_51_security.md](30_detailed_design/30_51_security.md)
- [30_52_failure_handling.md](30_detailed_design/30_52_failure_handling.md)
- [30_60_cli_adapters.md](30_detailed_design/30_60_cli_adapters.md)
- [30_61_causal_domain_ports.md](30_detailed_design/30_61_causal_domain_ports.md)
- [30_62_local_execution_publication.md](30_detailed_design/30_62_local_execution_publication.md)
- [30_63_causal_method_adapters.md](30_detailed_design/30_63_causal_method_adapters.md)
- [30_90_verification_traceability.md](30_detailed_design/30_90_verification_traceability.md)

## 4. Acceptance and promotion

現行の候補は未承認。製品正本へのpromotion、Gate PASS、Coding Authorization、science grantは未成立。G01/commonに必要な上位契約の意味整合性を先に確立し、後続Gate固有の実測・詳細実装指示は各Gateで完了する。
