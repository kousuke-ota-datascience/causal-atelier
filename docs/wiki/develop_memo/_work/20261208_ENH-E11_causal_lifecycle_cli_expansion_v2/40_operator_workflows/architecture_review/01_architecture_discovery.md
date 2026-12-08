# ENH-E11 v2 — Architecture discovery / baseline delta

Document class: Architecture discovery (Planning)
Status: AUTHOR_STATIC_DISCOVERY / runtime verification not executed
Baseline: a87334ba9736a2e039bdcb47f4b3ca476da1f7f5

## 1. Existing baseline facts

| Concern | Source / finding | Consequence |
|---|---|---|
| Product documents | six canonical documents exactly match archived pre-revision blobs (inventory §6) | do not repeat historical requirement rewrite solely because of workflow |
| Existing CLI | [config_schema.py](https://github.com/kousuke-ota-datascience/causal-atelier/blob/a87334ba9736a2e039bdcb47f4b3ca476da1f7f5/src/ariadne/interfaces/cli/config_schema.py): five strict v2 config classes, [manifest.py](https://github.com/kousuke-ota-datascience/causal-atelier/blob/a87334ba9736a2e039bdcb47f4b3ca476da1f7f5/src/ariadne/interfaces/cli/manifest.py): CliManifest DTO | preserve actual v2 inputs, manifest, behavior; new Local v1 dispatch separate |
| Entrypoints | [pyproject.toml](https://github.com/kousuke-ota-datascience/causal-atelier/blob/a87334ba9736a2e039bdcb47f4b3ca476da1f7f5/pyproject.toml): five standalone scientific scripts + API/worker; Python >=3.12,<3.13; causal-learn>=0.1.4.8; lightgbm predictive extra | new CLI entry is not present; preserve all legacy mappings and isolate optional scientific capabilities; lock/effective API must be verified |
| Product execution | [capabilities/causal/workflow.py](https://github.com/kousuke-ota-datascience/causal-atelier/blob/a87334ba9736a2e039bdcb47f4b3ca476da1f7f5/src/ariadne/capabilities/causal/workflow.py): CausalPlanner/StageRunner depend on Product enums, Execution, Result and workflow ports | Local orchestration must not depend on Product execution lifecycle |
| Product Scientific Core | [scientific/core_adapter.py](https://github.com/kousuke-ota-datascience/causal-atelier/blob/a87334ba9736a2e039bdcb47f4b3ca476da1f7f5/src/ariadne/scientific/core_adapter.py): existing Discovery/Identification/Estimation/Refutation/Sensitivity adapters use Product scientific ports | protect current callers; reuse scientific kernel rather than wrap new CLI around Product lifecycle |
| Legacy policy | [scientific_validation_service.py](https://github.com/kousuke-ota-datascience/causal-atelier/blob/a87334ba9736a2e039bdcb47f4b3ca476da1f7f5/src/ariadne/product/application/scientific_validation_service.py): ESTIMATOR_CAPABILITIES and separate Discovery/Identification branch | single new Local policy; bridge migration only in G10 with actual compatibility evidence |
| Archived candidate vs new release | source trees recursively compared: archive has 30 new source blobs, zero differing existing blobs and zero removed source blobs relative to release | all old G01 production changes absent in new baseline. Historical implementation is knowledge, not new Candidate. No code copy or reuse of old evidence |

Old architecture discovery and baseline scope reconciliation remain useful inputs. Current source tree existence and these read-only source findings are not runtime, test, or science PASS.

## 2. Implications

- preserve existing v2 architecture and E9/E10 capabilities. No global directory reorganization, legacy cleanup, or Product interface rewrite in G01.
- new Local entrypoint, file authority, lifecycle and typed Method/Graph contract are a material architecture change: conditional architecture review is required.
- new Application/Domain vs CLI/adapters dependency direction is essential; internal class/port shape is delegated. Existing public API/ABI remains protected.
- source paths from old Candidate are reusable design evidence, not mandatory internal class/file structures. Identify stable component roots and explicit scope before grant.
- Publisher must consume completed pure Graph/Manifest semantics. P02-before-P03 caused compatibility repair in old Run; adjust package DAG.
- Existing LightGBM declaration is observed, not a fresh reproduction of guard failure. Compare baseline and Candidate in same environment for required regression.

## 3. Remaining evidence

Full impact/import closure of each new component, actual Python3.12 dependency/API/FS verification, independent Reference and quantitative acceptance are not established by static discovery. The former is needed for contract protection and granted scope before freeze; implementation-dependent evidence belongs to the relevant new 07/999. Do not make G01 wait for unrelated later backend fit.

Provenance: [archived architecture discovery](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/40_operator_workflows/architecture_review/01_architecture_discovery.md), [archived release handoff](https://github.com/kousuke-ota-datascience/causal-atelier/blob/a87334ba9736a2e039bdcb47f4b3ca476da1f7f5/docs/wiki/develop_memo/_work/20261207_issue26_workflow_reengineering/release_handoff.md).
