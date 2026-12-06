# G01 Trial 01 置換候補の独立検証証跡

- 実行日 2026-11-29（JST）
- `TEST_START_SHA= b0a6b94ee8d43299d216638e8cbca267130c9e49`
- `FIXED_TRIAL_CANDIDATE_SHA= ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96`
- 旧候補 `72bcd6acaab6caf48827bf2bb6cd5e249afd658b`
- 現行契約の凍結 SHA `4a355403c2a66a76a6e2965e16fdf7637258e33e`、Gate 07 blob `88482fe1f1517a20875657d14011209985cb296f`

実行は既存の detached checkout `/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate` で開始・終了時の Git status がクリーン。旧候補 checkout は旧バンドル生成と負対照に使用した。baseline 依存ガードは `ff38f224` のファイルを一時 ext4 へ `git archive` で展開した。全 fixture は合成。新規 worktree は作成していない。

共通の pytest は既存 venv。B02 の標準 validator だけを一時ディレクトリへ追加した。Python 3.12.16 / jsonschema 4.19.2（attrs 26.1.0、jsonschema-specifications 2025.9.1、referencing 0.37.0、rpds-py 2026.9.1、typing-extensions 4.16.0）。CLI/CI/Schema/Wire の補助プローブは [既存再現コード](independent_probe_inputs.md)、AMD/BK プローブは [271の補助証跡](independent_acceptance_001_supplement.md) の source を使用。下の raw stdout/stderr はプロセス末尾の空白を除いた。

## 候補と環境

```text
ae40ab9e ENH-E11 Gate G01 Trial 01 P01 implementation checkpoint
 src/ariadne/shared/serialization/jcs.py            |  25 ++-
 .../g01/contract/test_jcs_context_independence.py  | 177 +++++++++++++++++++++
 2 files changed, 196 insertions(+), 6 deletions(-)
9bff61f0eae25236f95f31f2cd3e7c81291f0167 -> 3a76a0aa1698037354b284ba7b5a875300473ce6
3a76a0aa1698037354b284ba7b5a875300473ce6 -> 858c9f73366036a2d1445e558135cd521f611462
858c9f73366036a2d1445e558135cd521f611462 -> 7dcf2061dae3c8832b2b3ec9be6900ad6ee7edb6
7dcf2061dae3c8832b2b3ec9be6900ad6ee7edb6 -> 72bcd6acaab6caf48827bf2bb6cd5e249afd658b
72bcd6acaab6caf48827bf2bb6cd5e249afd658b -> 2e56c2a04f4d11d10fdcb7b3ad5c148ab6747d91
2e56c2a04f4d11d10fdcb7b3ad5c148ab6747d91 -> 4a355403c2a66a76a6e2965e16fdf7637258e33e
4a355403c2a66a76a6e2965e16fdf7637258e33e -> 29ec9170d7e620f32a65c95a3b15b692f6bc267c
29ec9170d7e620f32a65c95a3b15b692f6bc267c -> af304408e6daa37d395e0dc6ca2ba0c173cadd65
af304408e6daa37d395e0dc6ca2ba0c173cadd65 -> ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96
ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96 -> HEAD
88482fe1f1517a20875657d14011209985cb296f
88482fe1f1517a20875657d14011209985cb296f
88482fe1f1517a20875657d14011209985cb296f
M	docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/20_implementation_reports/G01/Trial01/E11-G01_01__implementation_completion.md
M	docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/20_implementation_reports/G01/Trial01/packages/E11-G01_01_P01__checkpoint.md
M	docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/20_implementation_reports/G01/Trial01/packages/E11-G01_01_P01__status.md
M	src/ariadne/shared/serialization/jcs.py
A	tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py

ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96
4dbcfa3368ec79390cfa4a5fcdad58cd6864f231
2d4677f2943f69aaa7d04b5663232794129190be
2b83110e86b26b7969fbddf8f98a727370ae19f7
650663a52557043f628d307ada99a16789b735fb
9d8064a5bd4ef4adabd728bceabb315e953d6a83
ext4
1000
1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb  uv.lock
3.12.16 (main, Nov 11 2026, 00:15:59) [Clang 23.1.3 ]
9.0.3 0.1.4.8
117 1fd46e30fdb9c3af93ba04eb8302f4b4a6c59f8e0c411a51d26b4dca908ba62a
```


## 保護範囲と回帰例外の事前照合

```bash
set -e
git diff --exit-code 72bcd6ac HEAD -- pyproject.toml uv.lock frontend tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py
git diff --exit-code ff38f224 HEAD -- frontend tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py
/mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python - <<'PY'
import ast,pathlib,subprocess,tomllib
src=pathlib.Path("src/ariadne/shared/serialization/jcs.py")
def parse(rev): return ast.parse(subprocess.check_output(["git","show",f"{rev}:{src}"]))
a,b=parse("72bcd6ac"),parse("HEAD")
def protected(root):
    return [ast.dump(x) for x in root.body if not (isinstance(x,ast.FunctionDef) and x.name=="_number" or isinstance(x,ast.ImportFrom) and x.module=="decimal")]
assert protected(a)==protected(b)
assert not any(isinstance(n,(ast.ImportFrom,ast.Import)) for n in ast.walk(next(x for x in b.body if isinstance(x,ast.FunctionDef) and x.name=="_number")))
base=tomllib.loads(subprocess.check_output(["git","show","ff38f224:pyproject.toml"]).decode())
live=tomllib.loads(pathlib.Path("pyproject.toml").read_text())
assert base["project"]["dependencies"]==live["project"]["dependencies"]
assert base["project"]["optional-dependencies"]==live["project"]["optional-dependencies"]
assert base.get("dependency-groups")==live.get("dependency-groups")
for p in pathlib.Path("src/ariadne/capabilities/causal").glob("*.py"):
    for module in ("lightgbm","dowhy","econml"):
        data=p.read_text().lower()
        assert f"import {module}" not in data and f"from {module}" not in data
print("Protected AST; dependency declarations, lock and frontend; no added import or dynamic loader")
PY
```

Exit 0。Protected AST、依存宣言、lock、frontend と旧テスト入力の一致。JCS の許可差分で import/動的ローダーを追加していない。依存ガードと navigation の2 node は記録270の適用条件を満たした。基準と置換候補で依存ガードを別実行した出力は下記に収録。

## 収集

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:. /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python -m pytest -p no:cacheprovider --collect-only -q tests/enhancement/enh_e11/g01 tests/scientific tests/product/test_cli_contract.py tests/product/test_enh_e4_g07_p03_cli_boundary.py tests/product/test_enh_e4_g04_result_artifact_contract.py tests/product/test_domain_and_snapshot.py tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py tests/product/test_enh_e5_g03_p02_identification_estimation_separation.py tests/product/test_enh_e3_causal_workflow_regression.py tests/product/test_estimator_compatibility_e1a.py
```

Exit 0。

```text
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks0]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks1]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks2]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks3]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks4]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks5]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks6]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks7]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks8]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks0]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks1]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks2]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks3]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks4]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks5]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks6]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks7]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks8]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement0]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement1]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement2]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement3]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement4]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement5]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement6]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement7]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement8]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[source-unobserved]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[source-right]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[lag-0]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[source_mark-circle]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[source_mark-UNKNOWN]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[target_mark-None]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[target-value6]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_duplicate_endpoint_pairs[False]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_duplicate_endpoint_pairs[True]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[method_id-P1-M05]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[backend-other]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[ci_test-None]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[ci_test-other]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[assumptions-value4]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[assumptions-value5]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[science_acceptance-PASS]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[source_refs-value7]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[parent_graph_ref-value8]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_strict_json_digest_and_immutable_values
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_malformed_content_ref[relative_key]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_malformed_content_ref[sha256]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[precision-6]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[restricted]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[ordinary]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[high-precision]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_frozen_jcs_vectors_keep_their_meaning_under_restricted_context
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_bundle_roundtrip_across_contexts_preserves_hashes_on_ext4
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-01]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-02]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-03]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-04]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-05]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-06]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-07]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":NaN}]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":Infinity}]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":-Infinity}]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":1,"a":2}]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":"\ud800"}]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":9007199254740993}]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_non_json_and_does_not_normalize
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[/abs]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[a/../b]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[.]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[a//b]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[z:/a]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[a\\b]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[a\x00]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[a\u202eb]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_json_and_yaml_study_preserve_projection
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_yaml_hard_errors[a: 1\na: 2]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_yaml_hard_errors[a: !!python/object:object {}]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_yaml_hard_errors[a: &a [*a]]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[top-schema_version-causal-analysis-spec/2-VERSION_UNSUPPORTED]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[top-unexpected-True-SCHEMA_INVALID]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[method-id-P1-M05-SCHEMA_INVALID]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[estimand-family-ATE-SCHEMA_INVALID]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[inference-requested-True-SCHEMA_INVALID]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[privacy-row_export_requested-True-PRIVACY_POLICY_CONFLICT]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_round_trip[False]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_round_trip[True]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_negative_reason_must_be_closed_singleton[codes0]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_negative_reason_must_be_closed_singleton[codes1]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_negative_reason_must_be_closed_singleton[codes2]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_negative_reason_must_be_closed_singleton[codes3]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_negative_reason_must_be_closed_singleton[codes4]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_positive_status[run_id-wrong]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_positive_status[technical_status-EXECUTION_FAILED]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_positive_status[manifest_relative_path-None]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_positive_status[science_acceptance-PASS]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_positive_status[reason_codes-value4]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_graph_ref_must_join_staged_descriptor[relative_key-graph.json]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_graph_ref_must_join_staged_descriptor[sha256-bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_graph_ref_must_join_staged_descriptor[media_type-text/plain]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_evidence_does_not_retain_mutable_aliases
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_method_config_rejection[bad_config0]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_method_config_rejection[bad_config1]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_method_config_rejection[bad_config2]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_method_config_rejection[bad_config3]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_method_config_rejection[bad_config4]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[missing-False]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[missing-True]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[extra-False]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[extra-True]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[duplicate-False]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[duplicate-True]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[wrong_output-False]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[wrong_output-True]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[row-False]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[row-True]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[self-False]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[self-True]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_study_projection[input_ref]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_study_projection[method]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_study_projection[request_hash]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_hash_domains
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_backend_empty_graph_against_independent_empty_dag[fisherz]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_backend_empty_graph_against_independent_empty_dag[chisq]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_backend_empty_graph_against_independent_empty_dag[gsq]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[bk-BACKEND_SEMANTICS_UNVERIFIED]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[empty_stratum-UNSUPPORTED_COMBINATION]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[four_per_cell-UNSUPPORTED_COMBINATION]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[bad_code-UNSUPPORTED_COMBINATION]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[float_code-UNSUPPORTED_COMBINATION]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[support_only_marginal-UNSUPPORTED_COMBINATION]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[resources-ELIGIBILITY_UNRESOLVED]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_fisherz_sample_and_conditioning_boundaries
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_numeric_threshold_comparison_and_two_sided_residual[condition]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_numeric_threshold_comparison_and_two_sided_residual[left]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_numeric_threshold_comparison_and_two_sided_residual[right]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_catalog_keeps_backend_factory_lazy_and_no_fallback
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_two_node_latent_observational_ambiguity
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_fisherz_latent_projection_preserves_uncertainty
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_qualified_collider_matches_independent_dag
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_fisherz_inadmissibility_calls_no_backend[rows0]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_fisherz_inadmissibility_calls_no_backend[rows1]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_fisherz_inadmissibility_calls_no_backend[rows2]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_fisherz_inadmissibility_calls_no_backend[rows3]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejects_exhaustion_after_partial_scan
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_categorical_design_token_domain_rules[invalid0]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_categorical_design_token_domain_rules[invalid1]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_categorical_design_token_domain_rules[invalid2]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_categorical_design_token_domain_rules[invalid3]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_categorical_design_token_domain_rules[invalid4]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_backend_node_order_mismatch_is_typed_and_stages_nothing
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_capability_unavailable_has_no_adapter_load
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_check_and_publish_retry_on_real_ext4
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_denies_row_request_before_composition
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[issuer]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[different_run]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[same_run_new_token]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[root]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[hash]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[policy]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[fake]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[invalid_token]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[legacy]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_begin_rejects_invalid_token_before_staging
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_use_case_aborts_only_before_publish[False]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_use_case_aborts_only_before_publish[True]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_failure_categories_without_publication[legacy-2]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_failure_categories_without_publication[hash-3]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_failure_categories_without_publication[bk-4]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_failure_categories_without_publication[existing-5]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_application_has_no_cli_implementation_import
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_publish_reader_and_equal_value_decision[False]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_publish_reader_and_equal_value_decision[True]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[missing]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[deny]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[uid]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[run]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[hash]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[other_fd]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[policy]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_diagnostics_detected_before_seal_even_with_correct_hash[{}]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_diagnostics_detected_before_seal_even_with_correct_hash[{"run_id":"other","operation":"DISCOVER","method_id":"P1-M06","reason_codes":["SCI_NO_ADMISSIBLE_PAG"]}]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_diagnostics_detected_before_seal_even_with_correct_hash[{"run_id":"test-run","operation":"DISCOVER","method_id":"P1-M06","reason_codes":["EXECUTION_FAILED"]}]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_diagnostics_detected_before_seal_even_with_correct_hash[{"run_id":"test-run","run_id":"test-run","operation":"DISCOVER","method_id":"P1-M06","reason_codes":["SCI_NO_ADMISSIBLE_PAG"]}]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_diagnostics_detected_before_seal_even_with_correct_hash[{"run_id":"test-run","operation":"DISCOVER","method_id":"P1-M06","reason_codes":["SCI_NO_ADMISSIBLE_PAG"],"extra":0}]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_status_reason_must_join_negative
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_content_reference_rejects_unsafe_file[mode]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_content_reference_rejects_unsafe_file[symlink]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_content_reference_rejects_unsafe_file[hardlink]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_content_reference_rejects_unsafe_file[bytes]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_content_reference_rejects_unsafe_file[missing]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_root_rejects_symlink_permissions_and_outside
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_sealed_mutation_and_marker_tamper
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_two_process_noreplace[True]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_two_process_noreplace[False]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_sigkill_at_rename_boundary[False]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_sigkill_at_rename_boundary[True]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_post_rename_fsync_error_is_indeterminate
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_kernel_faults_on_real_ext4_do_not_publish[fsync-28]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_kernel_faults_on_real_ext4_do_not_publish[renameat2-38]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_kernel_faults_on_real_ext4_do_not_publish[renameat2-22]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_kernel_faults_on_real_ext4_do_not_publish[renameat2-95]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_kernel_faults_on_real_ext4_do_not_publish[renameat2-18]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_checks_diagnostics_semantics_even_with_matching_hashes
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_ref_detects_real_inode_replacement
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_row_and_extra_inventory_are_denied
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_tmpfs_root_is_rejected
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_cross_run_dirfd_replacement_is_refused_before_rename
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rejects_legacy_manifest_even_with_matching_marker
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rejects_graph_provenance_even_when_all_descriptor_hashes_match[<lambda>-Graph fields]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rejects_graph_provenance_even_when_all_descriptor_hashes_match[<lambda>-CI does not agree]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rejects_graph_provenance_even_when_all_descriptor_hashes_match[<lambda>-dataset ContentRef does not agree]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rejects_graph_provenance_even_when_all_descriptor_hashes_match[<lambda>-parent for standalone G01]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rechecks_source_content_bytes_with_matching_provenance
tests/scientific/test_identification_e1a.py::test_eligibility_type_failure_is_a_saved_scientific_result[treatment-values0-UNSUPPORTED-CONTINUOUS]
tests/scientific/test_identification_e1a.py::test_eligibility_type_failure_is_a_saved_scientific_result[outcome-values1-BINARY-UNSUPPORTED]
tests/scientific/test_identification_e1a.py::test_missing_required_column_records_explicit_prerequisite_skips
tests/scientific/test_identification_e1a.py::test_eligibility_edge_cases_are_results_not_exceptions[one-treatment-arm]
tests/scientific/test_identification_e1a.py::test_eligibility_edge_cases_are_results_not_exceptions[small-sample]
tests/scientific/test_identification_e1a.py::test_eligibility_edge_cases_are_results_not_exceptions[propensity-not-estimable]
tests/scientific/test_identification_e1a.py::test_cpdags_do_not_hide_deterministic_input_errors
tests/scientific/test_identification_e1a.py::test_consistent_cpdags_remain_reviewable
tests/scientific/test_identification_e1a.py::test_randomized_design_allows_valid_pretreatment_adjustment
tests/scientific/test_identification_e1a.py::test_randomized_design_rejects_post_treatment_adjustment
tests/scientific/test_identification_e1a.py::test_collider_descendant_adjustment_is_path_relative
tests/scientific/test_identification_e1a.py::test_irrelevant_high_indegree_covariate_is_not_called_a_collider
tests/scientific/test_product_adapters.py::test_pc_and_ges_run_without_database_and_preserve_graph_semantics[pc]
tests/scientific/test_product_adapters.py::test_pc_and_ges_run_without_database_and_preserve_graph_semantics[ges]
tests/scientific/test_product_adapters.py::test_estimators_use_explicit_adjustment_and_recover_ate[difference_in_means-0.7]
tests/scientific/test_product_adapters.py::test_estimators_use_explicit_adjustment_and_recover_ate[ols-0.25]
tests/scientific/test_product_adapters.py::test_estimators_use_explicit_adjustment_and_recover_ate[ipw-0.4]
tests/scientific/test_product_adapters.py::test_estimators_use_explicit_adjustment_and_recover_ate[aipw-0.3]
tests/scientific/test_product_adapters.py::test_small_sample_is_scientific_result_not_exception
tests/scientific/test_product_adapters.py::test_missing_treatment_to_outcome_path_is_not_identified
tests/scientific/test_product_adapters.py::test_extreme_propensity_is_insufficient_overlap
tests/scientific/test_product_adapters.py::test_non_estimable_aipw_uncertainty_is_unreliable
tests/product/test_cli_contract.py::test_discovery_cli_writes_portable_manifest_without_web_identity
tests/product/test_cli_contract.py::test_estimation_cli_scientific_negative_result_exits_zero
tests/product/test_cli_contract.py::test_estimation_cli_uses_api_compatible_type_error_code
tests/product/test_cli_contract.py::test_cli_rejects_unknown_config_field
tests/product/test_enh_e4_g07_p03_cli_boundary.py::test_all_analysis_cli_scripts_match_explicit_classifications
tests/product/test_enh_e4_g07_p03_cli_boundary.py::test_low_level_cli_has_no_legacy_or_product_persistence_reachability
tests/product/test_enh_e4_g07_p03_cli_boundary.py::test_portable_cli_manifest_cannot_claim_product_persistent_identity
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac001_result_levels_and_ownership_validation_are_explicit
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac001_ac005_family_cardinality_contract_is_explicit
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac003_store_failure_leaves_no_metadata_and_cleans_written_siblings
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac003_db_failure_cleans_physical_object_and_cleanup_failure_is_reconcilable
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac004_typed_reuse_requires_semantic_id_and_typed_role
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac005_artifact_only_is_explicitly_allowed_or_rejected
tests/product/test_domain_and_snapshot.py::test_scientific_status_is_exact_current_result_type_design_contract
tests/product/test_domain_and_snapshot.py::test_snapshot_hash_is_order_stable_and_includes_context
tests/product/test_domain_and_snapshot.py::test_graph_round_trip_preserves_endpoints
tests/product/test_domain_and_snapshot.py::test_execution_state_machine_rejects_invalid_transition
tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_causal_runtime_operation_stage_and_input_matrix_are_preserved
tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_navigation_route_change_has_no_execution_revision_metadata
tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_no_prohibited_causal_runtime_dependency_is_declared
tests/product/test_enh_e5_g03_p02_identification_estimation_separation.py::test_causal_effect_comparison_requires_the_exact_semantic_key
tests/product/test_enh_e5_g03_p02_identification_estimation_separation.py::test_compatible_causal_effect_comparison_remains_available
tests/product/test_enh_e5_g03_p02_identification_estimation_separation.py::test_frontend_separates_identification_inputs_from_estimation_tuning
tests/product/test_enh_e3_causal_workflow_regression.py::test_causal_planner_builds_generic_plans_and_registry_resolves_every_operation
tests/product/test_enh_e3_causal_workflow_regression.py::test_every_existing_causal_operation_runs_through_generic_executor[DISCOVERY]
tests/product/test_enh_e3_causal_workflow_regression.py::test_every_existing_causal_operation_runs_through_generic_executor[IDENTIFICATION]
tests/product/test_enh_e3_causal_workflow_regression.py::test_every_existing_causal_operation_runs_through_generic_executor[ESTIMATION]
tests/product/test_enh_e3_causal_workflow_regression.py::test_every_existing_causal_operation_runs_through_generic_executor[REFUTATION]
tests/product/test_enh_e3_causal_workflow_regression.py::test_every_existing_causal_operation_runs_through_generic_executor[SENSITIVITY]
tests/product/test_enh_e3_causal_workflow_regression.py::test_artifact_binding_attempt_retry_failure_and_cancellation_keep_generic_meaning
tests/product/test_enh_e3_causal_workflow_regression.py::test_generic_workflow_has_no_causal_semantics_or_legacy_dependency
tests/product/test_estimator_compatibility_e1a.py::test_compatible_estimators_can_reuse_one_identification_result
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs0-difference_in_means-parameters0-ESTIMATOR_ESTIMAND_INCOMPATIBLE]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs1-ols-parameters1-ESTIMATOR_TREATMENT_TYPE_INCOMPATIBLE]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs2-ols-parameters2-ESTIMATOR_OUTCOME_TYPE_INCOMPATIBLE]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs3-difference_in_means-parameters3-ESTIMATOR_IDENTIFICATION_STRATEGY_INCOMPATIBLE]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs4-unknown-parameters4-ESTIMATOR_UNSUPPORTED]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs5-ols-parameters5-ESTIMATOR_PARAMETER_UNSUPPORTED]
tests/product/test_estimator_compatibility_e1a.py::test_estimator_adjustment_and_overlap_prerequisites_are_enforced

276 tests collected in 0.77s
```

## G01 と Scientific Core・Product 回帰

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:. /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python -m pytest -p no:cacheprovider -vv -ra --tb=short tests/enhancement/enh_e11/g01 tests/scientific tests/product/test_cli_contract.py tests/product/test_enh_e4_g07_p03_cli_boundary.py tests/product/test_enh_e4_g04_result_artifact_contract.py tests/product/test_domain_and_snapshot.py tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py tests/product/test_enh_e5_g03_p02_identification_estimation_separation.py tests/product/test_enh_e3_causal_workflow_regression.py tests/product/test_estimator_compatibility_e1a.py --deselect=tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_no_prohibited_causal_runtime_dependency_is_declared --deselect=tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_navigation_route_change_has_no_execution_revision_metadata
```

Exit 0。

```text
============================= test session starts ==============================
platform linux -- Python 3.12.16, pytest-9.0.3, pluggy-1.6.0 -- /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python
rootdir: /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate
configfile: pyproject.toml
plugins: anyio-4.14.1
collecting ... collected 276 items / 2 deselected / 274 selected

tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks0] PASSED [  0%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks1] PASSED [  0%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks2] PASSED [  1%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks3] PASSED [  1%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks4] PASSED [  1%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks5] PASSED [  2%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks6] PASSED [  2%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks7] PASSED [  2%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[False-marks8] PASSED [  3%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks0] PASSED [  3%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks1] PASSED [  4%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks2] PASSED [  4%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks3] PASSED [  4%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks4] PASSED [  5%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks5] PASSED [  5%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks6] PASSED [  5%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks7] PASSED [  6%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_every_pag_endpoint_pair_and_orientation_round_trips[True-marks8] PASSED [  6%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement0] PASSED [  6%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement1] PASSED [  7%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement2] PASSED [  7%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement3] PASSED [  8%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement4] PASSED [  8%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement5] PASSED [  8%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement6] PASSED [  9%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement7] PASSED [  9%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_graph_fields[replacement8] PASSED [  9%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[source-unobserved] PASSED [ 10%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[source-right] PASSED [ 10%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[lag-0] PASSED [ 10%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[source_mark-circle] PASSED [ 11%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[source_mark-UNKNOWN] PASSED [ 11%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[target_mark-None] PASSED [ 12%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_edges[target-value6] PASSED [ 12%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_duplicate_endpoint_pairs[False] PASSED [ 12%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_duplicate_endpoint_pairs[True] PASSED [ 13%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[method_id-P1-M05] PASSED [ 13%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[backend-other] PASSED [ 13%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[ci_test-None] PASSED [ 14%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[ci_test-other] PASSED [ 14%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[assumptions-value4] PASSED [ 14%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[assumptions-value5] PASSED [ 15%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[science_acceptance-PASS] PASSED [ 15%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[source_refs-value7] PASSED [ 16%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_invalid_g01_provenance[parent_graph_ref-value8] PASSED [ 16%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_strict_json_digest_and_immutable_values PASSED [ 16%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_malformed_content_ref[relative_key] PASSED [ 17%]
tests/enhancement/enh_e11/g01/contract/test_graph_evidence.py::test_rejects_malformed_content_ref[sha256] PASSED [ 17%]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[precision-6] PASSED [ 17%]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[restricted] PASSED [ 18%]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[ordinary] PASSED [ 18%]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[high-precision] PASSED [ 18%]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_frozen_jcs_vectors_keep_their_meaning_under_restricted_context PASSED [ 19%]
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_bundle_roundtrip_across_contexts_preserves_hashes_on_ext4 PASSED [ 19%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-01] PASSED [ 20%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-02] PASSED [ 20%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-03] PASSED [ 20%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-04] PASSED [ 21%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-05] PASSED [ 21%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-06] PASSED [ 21%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_golden_bytes[JCS-07] PASSED [ 22%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":NaN}] PASSED [ 22%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":Infinity}] PASSED [ 22%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":-Infinity}] PASSED [ 23%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":1,"a":2}] PASSED [ 23%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":"\ud800"}] PASSED [ 24%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_invalid_json[{"a":9007199254740993}] PASSED [ 24%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_jcs_rejects_non_json_and_does_not_normalize PASSED [ 24%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[/abs] PASSED [ 25%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[a/../b] PASSED [ 25%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[.] PASSED [ 25%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[a//b] PASSED [ 26%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[z:/a] PASSED [ 26%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[a\\b] PASSED [ 27%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[a\x00] PASSED [ 27%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_ref_lexical_rejection[a\u202eb] PASSED [ 27%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_json_and_yaml_study_preserve_projection PASSED [ 28%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_yaml_hard_errors[a: 1\na: 2] PASSED [ 28%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_yaml_hard_errors[a: !!python/object:object {}] PASSED [ 28%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_yaml_hard_errors[a: &a [*a]] PASSED [ 29%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[top-schema_version-causal-analysis-spec/2-VERSION_UNSUPPORTED] PASSED [ 29%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[top-unexpected-True-SCHEMA_INVALID] PASSED [ 29%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[method-id-P1-M05-SCHEMA_INVALID] PASSED [ 30%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[estimand-family-ATE-SCHEMA_INVALID] PASSED [ 30%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[inference-requested-True-SCHEMA_INVALID] PASSED [ 31%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_invalid_study[privacy-row_export_requested-True-PRIVACY_POLICY_CONFLICT] PASSED [ 31%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_round_trip[False] PASSED [ 31%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_round_trip[True] PASSED [ 32%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_negative_reason_must_be_closed_singleton[codes0] PASSED [ 32%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_negative_reason_must_be_closed_singleton[codes1] PASSED [ 32%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_negative_reason_must_be_closed_singleton[codes2] PASSED [ 33%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_negative_reason_must_be_closed_singleton[codes3] PASSED [ 33%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_negative_reason_must_be_closed_singleton[codes4] PASSED [ 33%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_positive_status[run_id-wrong] PASSED [ 34%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_positive_status[technical_status-EXECUTION_FAILED] PASSED [ 34%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_positive_status[manifest_relative_path-None] PASSED [ 35%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_positive_status[science_acceptance-PASS] PASSED [ 35%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_positive_status[reason_codes-value4] PASSED [ 35%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_graph_ref_must_join_staged_descriptor[relative_key-graph.json] PASSED [ 36%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_graph_ref_must_join_staged_descriptor[sha256-bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb] PASSED [ 36%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_graph_ref_must_join_staged_descriptor[media_type-text/plain] PASSED [ 36%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_evidence_does_not_retain_mutable_aliases PASSED [ 37%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_method_config_rejection[bad_config0] PASSED [ 37%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_method_config_rejection[bad_config1] PASSED [ 37%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_method_config_rejection[bad_config2] PASSED [ 38%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_method_config_rejection[bad_config3] PASSED [ 38%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_method_config_rejection[bad_config4] PASSED [ 39%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[missing-False] PASSED [ 39%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[missing-True] PASSED [ 39%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[extra-False] PASSED [ 40%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[extra-True] PASSED [ 40%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[duplicate-False] PASSED [ 40%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[duplicate-True] PASSED [ 41%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[wrong_output-False] PASSED [ 41%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[wrong_output-True] PASSED [ 41%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[row-False] PASSED [ 42%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[row-True] PASSED [ 42%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[self-False] PASSED [ 43%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_inventory_rejection[self-True] PASSED [ 43%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_study_projection[input_ref] PASSED [ 43%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_study_projection[method] PASSED [ 44%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_manifest_rejects_invalid_study_projection[request_hash] PASSED [ 44%]
tests/enhancement/enh_e11/g01/contract/test_local_codec.py::test_hash_domains PASSED [ 44%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_backend_empty_graph_against_independent_empty_dag[fisherz] PASSED [ 45%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_backend_empty_graph_against_independent_empty_dag[chisq] PASSED [ 45%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_backend_empty_graph_against_independent_empty_dag[gsq] PASSED [ 45%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[bk-BACKEND_SEMANTICS_UNVERIFIED] PASSED [ 46%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[empty_stratum-UNSUPPORTED_COMBINATION] PASSED [ 46%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[four_per_cell-UNSUPPORTED_COMBINATION] PASSED [ 47%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[bad_code-UNSUPPORTED_COMBINATION] PASSED [ 47%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[float_code-UNSUPPORTED_COMBINATION] PASSED [ 47%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[support_only_marginal-UNSUPPORTED_COMBINATION] PASSED [ 48%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejection_never_calls_backend[resources-ELIGIBILITY_UNRESOLVED] PASSED [ 48%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_fisherz_sample_and_conditioning_boundaries PASSED [ 48%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_numeric_threshold_comparison_and_two_sided_residual[condition] PASSED [ 49%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_numeric_threshold_comparison_and_two_sided_residual[left] PASSED [ 49%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_numeric_threshold_comparison_and_two_sided_residual[right] PASSED [ 50%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_catalog_keeps_backend_factory_lazy_and_no_fallback PASSED [ 50%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_two_node_latent_observational_ambiguity PASSED [ 50%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_fisherz_latent_projection_preserves_uncertainty PASSED [ 51%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_qualified_collider_matches_independent_dag PASSED [ 51%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_fisherz_inadmissibility_calls_no_backend[rows0] PASSED [ 51%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_fisherz_inadmissibility_calls_no_backend[rows1] PASSED [ 52%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_fisherz_inadmissibility_calls_no_backend[rows2] PASSED [ 52%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_fisherz_inadmissibility_calls_no_backend[rows3] PASSED [ 52%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_preflight_rejects_exhaustion_after_partial_scan PASSED [ 53%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_categorical_design_token_domain_rules[invalid0] PASSED [ 53%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_categorical_design_token_domain_rules[invalid1] PASSED [ 54%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_categorical_design_token_domain_rules[invalid2] PASSED [ 54%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_categorical_design_token_domain_rules[invalid3] PASSED [ 54%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_categorical_design_token_domain_rules[invalid4] PASSED [ 55%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_backend_node_order_mismatch_is_typed_and_stages_nothing PASSED [ 55%]
tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_capability_unavailable_has_no_adapter_load PASSED [ 55%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_check_and_publish_retry_on_real_ext4 PASSED [ 56%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_denies_row_request_before_composition PASSED [ 56%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[issuer] PASSED [ 56%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[different_run] PASSED [ 57%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[same_run_new_token] PASSED [ 57%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[root] PASSED [ 58%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[hash] PASSED [ 58%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[policy] PASSED [ 58%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[fake] PASSED [ 59%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[invalid_token] PASSED [ 59%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_abort_refuses_mismatched_sessions_without_mutation[legacy] PASSED [ 59%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_begin_rejects_invalid_token_before_staging PASSED [ 60%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_use_case_aborts_only_before_publish[False] PASSED [ 60%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_use_case_aborts_only_before_publish[True] PASSED [ 60%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_failure_categories_without_publication[legacy-2] PASSED [ 61%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_failure_categories_without_publication[hash-3] PASSED [ 61%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_failure_categories_without_publication[bk-4] PASSED [ 62%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_cli_failure_categories_without_publication[existing-5] PASSED [ 62%]
tests/enhancement/enh_e11/g01/integration/test_local_cli.py::test_application_has_no_cli_implementation_import PASSED [ 62%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_publish_reader_and_equal_value_decision[False] PASSED [ 63%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_publish_reader_and_equal_value_decision[True] PASSED [ 63%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[missing] PASSED [ 63%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[deny] PASSED [ 64%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[uid] PASSED [ 64%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[run] PASSED [ 64%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[hash] PASSED [ 65%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[other_fd] PASSED [ 65%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_privacy_rejects_before_marker[policy] PASSED [ 66%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_diagnostics_detected_before_seal_even_with_correct_hash[{}] PASSED [ 66%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_diagnostics_detected_before_seal_even_with_correct_hash[{"run_id":"other","operation":"DISCOVER","method_id":"P1-M06","reason_codes":["SCI_NO_ADMISSIBLE_PAG"]}] PASSED [ 66%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_diagnostics_detected_before_seal_even_with_correct_hash[{"run_id":"test-run","operation":"DISCOVER","method_id":"P1-M06","reason_codes":["EXECUTION_FAILED"]}] PASSED [ 67%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_diagnostics_detected_before_seal_even_with_correct_hash[{"run_id":"test-run","run_id":"test-run","operation":"DISCOVER","method_id":"P1-M06","reason_codes":["SCI_NO_ADMISSIBLE_PAG"]}] PASSED [ 67%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_diagnostics_detected_before_seal_even_with_correct_hash[{"run_id":"test-run","operation":"DISCOVER","method_id":"P1-M06","reason_codes":["SCI_NO_ADMISSIBLE_PAG"],"extra":0}] PASSED [ 67%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_status_reason_must_join_negative PASSED [ 68%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_content_reference_rejects_unsafe_file[mode] PASSED [ 68%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_content_reference_rejects_unsafe_file[symlink] PASSED [ 68%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_content_reference_rejects_unsafe_file[hardlink] PASSED [ 69%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_content_reference_rejects_unsafe_file[bytes] PASSED [ 69%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_content_reference_rejects_unsafe_file[missing] PASSED [ 70%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_root_rejects_symlink_permissions_and_outside PASSED [ 70%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_sealed_mutation_and_marker_tamper PASSED [ 70%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_two_process_noreplace[True] PASSED [ 71%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_two_process_noreplace[False] PASSED [ 71%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_sigkill_at_rename_boundary[False] PASSED [ 71%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_sigkill_at_rename_boundary[True] PASSED [ 72%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_post_rename_fsync_error_is_indeterminate PASSED [ 72%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_kernel_faults_on_real_ext4_do_not_publish[fsync-28] PASSED [ 72%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_kernel_faults_on_real_ext4_do_not_publish[renameat2-38] PASSED [ 73%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_kernel_faults_on_real_ext4_do_not_publish[renameat2-22] PASSED [ 73%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_kernel_faults_on_real_ext4_do_not_publish[renameat2-95] PASSED [ 74%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_kernel_faults_on_real_ext4_do_not_publish[renameat2-18] PASSED [ 74%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_checks_diagnostics_semantics_even_with_matching_hashes PASSED [ 74%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_ref_detects_real_inode_replacement PASSED [ 75%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_row_and_extra_inventory_are_denied PASSED [ 75%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_tmpfs_root_is_rejected PASSED [ 75%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_cross_run_dirfd_replacement_is_refused_before_rename PASSED [ 76%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rejects_legacy_manifest_even_with_matching_marker PASSED [ 76%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rejects_graph_provenance_even_when_all_descriptor_hashes_match[<lambda>-Graph fields] PASSED [ 77%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rejects_graph_provenance_even_when_all_descriptor_hashes_match[<lambda>-CI does not agree] PASSED [ 77%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rejects_graph_provenance_even_when_all_descriptor_hashes_match[<lambda>-dataset ContentRef does not agree] PASSED [ 77%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rejects_graph_provenance_even_when_all_descriptor_hashes_match[<lambda>-parent for standalone G01] PASSED [ 78%]
tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_reader_rechecks_source_content_bytes_with_matching_provenance PASSED [ 78%]
tests/scientific/test_identification_e1a.py::test_eligibility_type_failure_is_a_saved_scientific_result[treatment-values0-UNSUPPORTED-CONTINUOUS] PASSED [ 78%]
tests/scientific/test_identification_e1a.py::test_eligibility_type_failure_is_a_saved_scientific_result[outcome-values1-BINARY-UNSUPPORTED] PASSED [ 79%]
tests/scientific/test_identification_e1a.py::test_missing_required_column_records_explicit_prerequisite_skips PASSED [ 79%]
tests/scientific/test_identification_e1a.py::test_eligibility_edge_cases_are_results_not_exceptions[one-treatment-arm] PASSED [ 79%]
tests/scientific/test_identification_e1a.py::test_eligibility_edge_cases_are_results_not_exceptions[small-sample] PASSED [ 80%]
tests/scientific/test_identification_e1a.py::test_eligibility_edge_cases_are_results_not_exceptions[propensity-not-estimable] PASSED [ 80%]
tests/scientific/test_identification_e1a.py::test_cpdags_do_not_hide_deterministic_input_errors PASSED [ 81%]
tests/scientific/test_identification_e1a.py::test_consistent_cpdags_remain_reviewable PASSED [ 81%]
tests/scientific/test_identification_e1a.py::test_randomized_design_allows_valid_pretreatment_adjustment PASSED [ 81%]
tests/scientific/test_identification_e1a.py::test_randomized_design_rejects_post_treatment_adjustment PASSED [ 82%]
tests/scientific/test_identification_e1a.py::test_collider_descendant_adjustment_is_path_relative PASSED [ 82%]
tests/scientific/test_identification_e1a.py::test_irrelevant_high_indegree_covariate_is_not_called_a_collider PASSED [ 82%]
tests/scientific/test_product_adapters.py::test_pc_and_ges_run_without_database_and_preserve_graph_semantics[pc] PASSED [ 83%]
tests/scientific/test_product_adapters.py::test_pc_and_ges_run_without_database_and_preserve_graph_semantics[ges] PASSED [ 83%]
tests/scientific/test_product_adapters.py::test_estimators_use_explicit_adjustment_and_recover_ate[difference_in_means-0.7] PASSED [ 83%]
tests/scientific/test_product_adapters.py::test_estimators_use_explicit_adjustment_and_recover_ate[ols-0.25] PASSED [ 84%]
tests/scientific/test_product_adapters.py::test_estimators_use_explicit_adjustment_and_recover_ate[ipw-0.4] PASSED [ 84%]
tests/scientific/test_product_adapters.py::test_estimators_use_explicit_adjustment_and_recover_ate[aipw-0.3] PASSED [ 85%]
tests/scientific/test_product_adapters.py::test_small_sample_is_scientific_result_not_exception PASSED [ 85%]
tests/scientific/test_product_adapters.py::test_missing_treatment_to_outcome_path_is_not_identified PASSED [ 85%]
tests/scientific/test_product_adapters.py::test_extreme_propensity_is_insufficient_overlap PASSED [ 86%]
tests/scientific/test_product_adapters.py::test_non_estimable_aipw_uncertainty_is_unreliable PASSED [ 86%]
tests/product/test_cli_contract.py::test_discovery_cli_writes_portable_manifest_without_web_identity PASSED [ 86%]
tests/product/test_cli_contract.py::test_estimation_cli_scientific_negative_result_exits_zero PASSED [ 87%]
tests/product/test_cli_contract.py::test_estimation_cli_uses_api_compatible_type_error_code PASSED [ 87%]
tests/product/test_cli_contract.py::test_cli_rejects_unknown_config_field PASSED [ 87%]
tests/product/test_enh_e4_g07_p03_cli_boundary.py::test_all_analysis_cli_scripts_match_explicit_classifications PASSED [ 88%]
tests/product/test_enh_e4_g07_p03_cli_boundary.py::test_low_level_cli_has_no_legacy_or_product_persistence_reachability PASSED [ 88%]
tests/product/test_enh_e4_g07_p03_cli_boundary.py::test_portable_cli_manifest_cannot_claim_product_persistent_identity PASSED [ 89%]
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac001_result_levels_and_ownership_validation_are_explicit PASSED [ 89%]
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac001_ac005_family_cardinality_contract_is_explicit PASSED [ 89%]
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac003_store_failure_leaves_no_metadata_and_cleans_written_siblings PASSED [ 90%]
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac003_db_failure_cleans_physical_object_and_cleanup_failure_is_reconcilable PASSED [ 90%]
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac004_typed_reuse_requires_semantic_id_and_typed_role PASSED [ 90%]
tests/product/test_enh_e4_g04_result_artifact_contract.py::test_g04_ac005_artifact_only_is_explicitly_allowed_or_rejected PASSED [ 91%]
tests/product/test_domain_and_snapshot.py::test_scientific_status_is_exact_current_result_type_design_contract PASSED [ 91%]
tests/product/test_domain_and_snapshot.py::test_snapshot_hash_is_order_stable_and_includes_context PASSED [ 91%]
tests/product/test_domain_and_snapshot.py::test_graph_round_trip_preserves_endpoints PASSED [ 92%]
tests/product/test_domain_and_snapshot.py::test_execution_state_machine_rejects_invalid_transition PASSED [ 92%]
tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_causal_runtime_operation_stage_and_input_matrix_are_preserved PASSED [ 93%]
tests/product/test_enh_e5_g03_p02_identification_estimation_separation.py::test_causal_effect_comparison_requires_the_exact_semantic_key PASSED [ 93%]
tests/product/test_enh_e5_g03_p02_identification_estimation_separation.py::test_compatible_causal_effect_comparison_remains_available PASSED [ 93%]
tests/product/test_enh_e5_g03_p02_identification_estimation_separation.py::test_frontend_separates_identification_inputs_from_estimation_tuning PASSED [ 94%]
tests/product/test_enh_e3_causal_workflow_regression.py::test_causal_planner_builds_generic_plans_and_registry_resolves_every_operation PASSED [ 94%]
tests/product/test_enh_e3_causal_workflow_regression.py::test_every_existing_causal_operation_runs_through_generic_executor[DISCOVERY] PASSED [ 94%]
tests/product/test_enh_e3_causal_workflow_regression.py::test_every_existing_causal_operation_runs_through_generic_executor[IDENTIFICATION] PASSED [ 95%]
tests/product/test_enh_e3_causal_workflow_regression.py::test_every_existing_causal_operation_runs_through_generic_executor[ESTIMATION] PASSED [ 95%]
tests/product/test_enh_e3_causal_workflow_regression.py::test_every_existing_causal_operation_runs_through_generic_executor[REFUTATION] PASSED [ 95%]
tests/product/test_enh_e3_causal_workflow_regression.py::test_every_existing_causal_operation_runs_through_generic_executor[SENSITIVITY] PASSED [ 96%]
tests/product/test_enh_e3_causal_workflow_regression.py::test_artifact_binding_attempt_retry_failure_and_cancellation_keep_generic_meaning PASSED [ 96%]
tests/product/test_enh_e3_causal_workflow_regression.py::test_generic_workflow_has_no_causal_semantics_or_legacy_dependency PASSED [ 97%]
tests/product/test_estimator_compatibility_e1a.py::test_compatible_estimators_can_reuse_one_identification_result PASSED [ 97%]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs0-difference_in_means-parameters0-ESTIMATOR_ESTIMAND_INCOMPATIBLE] PASSED [ 97%]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs1-ols-parameters1-ESTIMATOR_TREATMENT_TYPE_INCOMPATIBLE] PASSED [ 98%]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs2-ols-parameters2-ESTIMATOR_OUTCOME_TYPE_INCOMPATIBLE] PASSED [ 98%]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs3-difference_in_means-parameters3-ESTIMATOR_IDENTIFICATION_STRATEGY_INCOMPATIBLE] PASSED [ 98%]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs4-unknown-parameters4-ESTIMATOR_UNSUPPORTED] PASSED [ 99%]
tests/product/test_estimator_compatibility_e1a.py::test_incompatible_estimator_contract_is_rejected_at_submission[uow_kwargs5-ols-parameters5-ESTIMATOR_PARAMETER_UNSUPPORTED] PASSED [ 99%]
tests/product/test_estimator_compatibility_e1a.py::test_estimator_adjustment_and_overlap_prerequisites_are_enforced PASSED [100%]

=============================== warnings summary ===============================
tests/enhancement/enh_e11/g01/integration/test_local_publication.py: 11 warnings
  /home/bigbrother/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=39) is multi-threaded, use of fork() may lead to deadlocks in the child.
    self.pid = os.fork()

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=============== 274 passed, 2 deselected, 11 warnings in 36.70s ================
```

## 旧 JCS に置換候補の新規テストを適用する負対照

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-independent-candidate/src:/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python -c 'import pathlib,pytest; from ariadne.shared.serialization import jcs; assert pathlib.Path(jcs.__file__).is_relative_to("/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-independent-candidate/src"); raise SystemExit(pytest.main(["-p","no:cacheprovider","-q","--tb=short","tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[precision-6]"]))'
```

Exit 1。

```text
F                                                                        [100%]
=================================== FAILURES ===================================
_ test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[precision-6] _
tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py:62: in test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context
    assert jcs.canonical_bytes({"alpha": ALPHA}) == EXPECTED_ALPHA
E   assert b'{"alpha":0.123457}' == b'{"alpha":0.123456789}'
E
E     At index 16 diff: b'7' != b'6'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py::test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[precision-6]
1 failed in 0.53s
```

## 旧候補の実 ext4 バンドルの読戻し

```bash
/mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python /tmp/e11-g01-20261129-cross.py /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-independent-candidate /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work
```

Exit 0。

```text
generate 0 {"run_id": "test-local", "technical_status": "COMPLETED", "science_acceptance": "NOT_EVALUATED", "manifest_relative_path": "runs/test-local/manifest.json"}
original physical hashes {"_COMMITTED.json": "d6322bebba881bdd23105587aaa26b68fc623a9d4aa046fb0e54a35f8c23a2c1", "graph.json": "f931eb217daab5c292a2d3363873b4d571169925104af9107431506e38f5937b", "manifest.json": "0d9806b48c81eeefe839c2f5b44f150030f6c78ea16f2ae77f62170fb22429e4", "status.json": "3e7622807518fdc1dd48f713bd56d631ba0dd2c2e560628971ce51fbc351bdc1", "study.json": "0eafa62cb63af7fa6cbe6c8fc82f5a8ce0aa0c9090344d0889ac264fc80cba76"} Graph semantic be7144ca96823095b33f515dacf8902a13ff869bb6c70ff551631a29e906a1b5
reuse 0 {"run_id": "test-local", "technical_status": "COMPLETED", "science_acceptance": "NOT_EVALUATED", "manifest_relative_path": "runs/test-local/manifest.json"}
conflict 0 {"technical_status": "FAILED", "science_acceptance": "NOT_EVALUATED", "reason_code": "RUN_ID_CONFLICT", "phase": "publication", "manifest_relative_path": null} RUN_ID_CONFLICT phase=publication
corrupt 0 ARTIFACT_HASH_MISMATCH
```

## 既存依存ガードの基準・置換候補再現と JCS 旧新対照

```bash
/mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python /tmp/e11-g01-20261129-guard.py /mnt/wsl/workspace/repositories/causal-atelier /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-independent-candidate tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_no_prohibited_causal_runtime_dependency_is_declared tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py
```

Exit 0。

```text
pytest /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/e11-nov29-regression-baseline-2twyw30g tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_no_prohibited_causal_runtime_dependency_is_declared exit 1 F                                                                        [100%]
=================================== FAILURES ===================================
___________ test_no_prohibited_causal_runtime_dependency_is_declared ___________
tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py:87: in test_no_prohibited_causal_runtime_dependency_is_declared
    assert dependency not in project_config
E   assert 'lightgbm' not in '[project]\n...3.0.2",\n]\n'
E
E     'lightgbm' is contained here:
E        = [
E           "lightgbm>=4.7.0,<4.8",
E     ?      ++++++++
E           "shap>=0.52.0,<0.53",
E           "lime==0.2.0.1",...
E
E     ...Full output truncated (71 lines hidden), use '-vv' to show
=========================== short test summary info ============================
FAILED tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_no_prohibited_causal_runtime_dependency_is_declared
1 failed in 0.06s

pytest /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_no_prohibited_causal_runtime_dependency_is_declared exit 1 F                                                                        [100%]
=================================== FAILURES ===================================
___________ test_no_prohibited_causal_runtime_dependency_is_declared ___________
tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py:87: in test_no_prohibited_causal_runtime_dependency_is_declared
    assert dependency not in project_config
E   assert 'lightgbm' not in '[project]\n...3.0.2",\n]\n'
E
E     'lightgbm' is contained here:
E        = [
E           "lightgbm>=4.7.0,<4.8",
E     ?      ++++++++
E           "shap>=0.52.0,<0.53",
E           "lime==0.2.0.1",...
E
E     ...Full output truncated (72 lines hidden), use '-vv' to show
=========================== short test summary info ============================
FAILED tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_no_prohibited_causal_runtime_dependency_is_declared
1 failed in 0.07s

counterexample /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-independent-candidate exit 1 b'{"alpha":0.123457}' 8767723d9bf928dac36e5e25119c72f134a874a869a89b973818b7169d1a33b0
 Traceback (most recent call last):
  File "<string>", line 7, in <module>
AssertionError

counterexample /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate exit 0 b'{"alpha":0.123456789}' 55968803059efe675dcd30f924acdb2ab19a2cb9e6061cd18ed4feea0c2e9231
```

## AMD-001–003・Publisher・Reader・Privacy・非 null BK の追補

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate/src:/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate E11_PROBE_ROOT=/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python -u /tmp/e11-g01-271-mechanical.py
```

Exit 0。

```text
006 VALIDATING valid abort closed FD and quarantined bytes; ABORTED rejected repeat
006 PUBLISHING/COMMITTED denied; wrong/null token preserves both stages, FDs, and existing final
006 PREPARING facade abort denied
006 INDETERMINATE facade abort denied
007/008 negative-envelope valid before controlled change; Reader refuses after SCHEMA_INVALID
007/008 duplicate-inventory valid before controlled change; Reader refuses after SCHEMA_INVALID
007/008 unsafe-relative-key valid before controlled change; Reader refuses after SCHEMA_INVALID
007/008 status-mismatch valid before controlled change; Reader refuses after SCHEMA_INVALID
007/008 symlink-status valid before controlled change; Reader refuses after NOT_COMMITTED
007/008 extra-row valid before controlled change; Reader refuses after PRIVATE_ARTIFACT_DENIED
007 AMD-001 malformed descriptor SCHEMA_INVALID
007 AMD-001 fabricated SHA HASH_INVALID
007 AMD-001 graph bare key SCHEMA_INVALID
007 AMD-001 graph MIME SCHEMA_INVALID
007 AMD-001 missing runtime SCHEMA_INVALID
007 AMD-001 invalid runtime facts SCHEMA_INVALID
007 AMD-001 status wrong run SCHEMA_INVALID
007 AMD-001 technical error as SCI SCHEMA_INVALID
009 inverse-linalg typed rejection; fit=0; writes=0
009 inverse-nonfinite typed rejection; fit=0; writes=0
009 partial-exact-one typed rejection; fit=0; writes=0
009 partial-over-one typed rejection; fit=0; writes=0
009 partial-nonfinite typed rejection; fit=0; writes=0
{"run_id": "test-local", "technical_status": "COMPLETED", "science_acceptance": "NOT_EVALUATED", "manifest_relative_path": "runs/test-local/manifest.json"}
013 same Policy.check at Application and selected Adapter [('accept', 'fisherz', 'ScientificEligibilityPolicy'), ('accept', 'fisherz', 'ScientificEligibilityPolicy')] registry count 1
008/012 stage exit 5 PUBLICATION_FAILED app abort 1 cleanup diagnostic False
008/012 graph-key exit 4 BACKEND_GRAPH_INVALID app abort 1 cleanup diagnostic False
008/012 graph-sha exit 4 BACKEND_GRAPH_INVALID app abort 1 cleanup diagnostic False
008/012 graph-mime exit 4 BACKEND_GRAPH_INVALID app abort 1 cleanup diagnostic False
008/012 status exit 5 SCHEMA_INVALID app abort 1 cleanup diagnostic True
008/012 privacy exit 3 PRIVACY_POLICY_CONFLICT app abort 1 cleanup diagnostic True
008/012 publish-before exit 5 PUBLICATION_FAILED app abort 0 cleanup diagnostic False
008/012 publish-after exit 5 PUBLICATION_INDETERMINATE app abort 0 cleanup diagnostic False
009 n=|S|+4 n=5 conditional PASS; invertible near-singular cond*eps 0.00044412767916224803
011/013 empty BK exit 4, fit=0, stage=0, JSON lines=1
011/013 contradictory BK exit 4, fit=0, stage=0, JSON lines=1
007 unsafe ContentRef '/absolute' SCHEMA_INVALID
007 unsafe ContentRef 'dir//file' SCHEMA_INVALID
007 unsafe ContentRef 'dir\\file' SCHEMA_INVALID
007 unsafe ContentRef 'bad\x00file' SCHEMA_INVALID
012 stale root inode replaced; seal denied PRIVACY_POLICY_CONFLICT Marker=0
013 immutable registry maps; P1-M06 sole entry; shared ScientificEligibilityPolicy source inspected
```

## 実 CLI、Reader、AMD-004 の追補

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate/src:/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate E11_CANDIDATE_SHA=ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96 /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python -u /tmp/e11-g01-20261129-probes/e11_g01_trial01_independent_cli_audit.py /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work
```

Exit 0。

```text
case full
CLI 0 {"manifest_relative_path": null, "run_id": "test-local", "science_acceptance": "NOT_EVALUATED", "technical_status": "PREFLIGHT_OK"} stderr
CLI 0 {"manifest_relative_path": "runs/test-local/manifest.json", "run_id": "test-local", "science_acceptance": "NOT_EVALUATED", "technical_status": "COMPLETED"} stderr
CLI 0 {"manifest_relative_path": "runs/test-local/manifest.json", "run_id": "test-local", "science_acceptance": "NOT_EVALUATED", "technical_status": "COMPLETED"} stderr
case corrupt_status
CLI 0 {"manifest_relative_path": null, "run_id": "test-local", "science_acceptance": "NOT_EVALUATED", "technical_status": "PREFLIGHT_OK"} stderr
CLI 0 {"manifest_relative_path": "runs/test-local/manifest.json", "run_id": "test-local", "science_acceptance": "NOT_EVALUATED", "technical_status": "COMPLETED"} stderr
CLI 5 {"manifest_relative_path": null, "phase": "publication", "reason_code": "SCHEMA_INVALID", "science_acceptance": "NOT_EVALUATED", "technical_status": "FAILED"} stderr SCHEMA_INVALID phase=publication
case invalid_question
CLI 2 {"manifest_relative_path": null, "phase": "configuration", "reason_code": "UNSUPPORTED_COMBINATION", "science_acceptance": "NOT_EVALUATED", "technical_status": "FAILED"} stderr UNSUPPORTED_COMBINATION phase=configuration
case invalid_design_order
CLI 2 {"manifest_relative_path": null, "phase": "configuration", "reason_code": "UNSUPPORTED_COMBINATION", "science_acceptance": "NOT_EVALUATED", "technical_status": "FAILED"} stderr UNSUPPORTED_COMBINATION phase=configuration
case old_row_flag
CLI 2 {"manifest_relative_path": null, "phase": "configuration", "reason_code": "SCHEMA_INVALID", "science_acceptance": "NOT_EVALUATED", "technical_status": "FAILED"} stderr SCHEMA_INVALID phase=configuration
case row_opt_in
CLI 3 {"manifest_relative_path": null, "phase": "privacy", "reason_code": "PRIVACY_DENIED", "science_acceptance": "NOT_EVALUATED", "technical_status": "FAILED"} stderr PRIVACY_DENIED phase=privacy
case noncontiguous_chisq
Independent balanced-table minimum for observed levels per nonempty stratum 5
CLI 0 {"manifest_relative_path": "runs/test-local/manifest.json", "run_id": "test-local", "science_acceptance": "NOT_EVALUATED", "technical_status": "COMPLETED"} stderr
case noncontiguous_gsq
Independent balanced-table minimum for observed levels per nonempty stratum 5
CLI 0 {"manifest_relative_path": "runs/test-local/manifest.json", "run_id": "test-local", "science_acceptance": "NOT_EVALUATED", "technical_status": "COMPLETED"} stderr
case e_lt_5
Independent balanced-table minimum for observed levels per nonempty stratum 4
CLI 2 {"manifest_relative_path": null, "phase": "configuration", "reason_code": "UNSUPPORTED_COMBINATION", "science_acceptance": "NOT_EVALUATED", "technical_status": "FAILED"} stderr UNSUPPORTED_COMBINATION phase=configuration
case absent_domain
Independent balanced-table minimum for observed levels per nonempty stratum 5
CLI 2 {"manifest_relative_path": null, "phase": "configuration", "reason_code": "UNSUPPORTED_COMBINATION", "science_acceptance": "NOT_EVALUATED", "technical_status": "FAILED"} stderr UNSUPPORTED_COMBINATION phase=configuration
case empty_bk
CLI 4 {"manifest_relative_path": null, "phase": "engine", "reason_code": "BACKEND_SEMANTICS_UNVERIFIED", "science_acceptance": "NOT_EVALUATED", "technical_status": "FAILED"} stderr BACKEND_SEMANTICS_UNVERIFIED phase=engine
case conflicting_bk
CLI 4 {"manifest_relative_path": null, "phase": "engine", "reason_code": "BACKEND_SEMANTICS_UNVERIFIED", "science_acceptance": "NOT_EVALUATED", "technical_status": "FAILED"} stderr BACKEND_SEMANTICS_UNVERIFIED phase=engine
AMD-004 exact six-entry positive PASS
AMD-004 rejected remove ariadne-discover
AMD-004 rejected remove ariadne-causal-local
AMD-004 rejected redirect_in ariadne-discover
AMD-004 rejected redirect_in ariadne-causal-local
AMD-004 rejected redirect_out ariadne-discover
AMD-004 rejected redirect_out ariadne-causal-local
AMD-004 rejected extra in-namespace
```

## Fisher Z / actual Parquet CI 境界

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate/src:/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python -u /tmp/e11-g01-20261129-probes/e11_g01_trial01_independent_ci_audit.py /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work
```

Exit 0。

```text
float64 all-S 0 1 () condition*eps 2.220446049250313e-16 residual row sums [np.float64(0.0), np.float64(0.0)] partial r -0.0
float64 all-S 0 1 (2,) condition*eps 2.220446049250313e-16 residual row sums [np.float64(0.0), np.float64(0.0)] partial r -0.0
float64 all-S 0 2 () condition*eps 2.220446049250313e-16 residual row sums [np.float64(0.0), np.float64(0.0)] partial r -0.0
float64 all-S 0 2 (1,) condition*eps 2.220446049250313e-16 residual row sums [np.float64(0.0), np.float64(0.0)] partial r -0.0
float64 all-S 1 2 () condition*eps 2.220446049250313e-16 residual row sums [np.float64(0.0), np.float64(0.0)] partial r -0.0
float64 all-S 1 2 (0,) condition*eps 2.220446049250313e-16 residual row sums [np.float64(0.0), np.float64(0.0)] partial r -0.0
effective policy exhaustive count 6
no fit n=|S|+3 UNSUPPORTED_COMBINATION configuration
no fit rank deficient ELIGIBILITY_UNRESOLVED engine
no fit near singular ELIGIBILITY_UNRESOLVED engine
{"technical_status": "FAILED", "science_acceptance": "NOT_EVALUATED", "reason_code": "UNSUPPORTED_COMBINATION", "phase": "configuration", "manifest_relative_path": null}
UNSUPPORTED_COMBINATION phase=configuration
Parquet NaN: fit count 0, staging absent
```

## B02/B04・Golden JCS

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate/src:/tmp/e11-g01-nov29-schema /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python -u /tmp/e11-g01-20261129-probes/e11_g01_trial01_independent_schema_audit.py docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/23_api_interface_design/schema_drafts
```

Exit 0。

```text
mkdir -p failed for path /home/bigbrother/.config/matplotlib: [Errno 30] Read-only file system: '/home/bigbrother/.config/matplotlib'
Matplotlib created a temporary cache directory at /tmp/matplotlib-isdqs4wr because there was an issue with the default path (/home/bigbrother/.config/matplotlib); it is highly recommended to set the MPLCONFIGDIR environment variable to a writable directory, in particular to speed up the import of Matplotlib and to better support multiprocessing.
Schema e11_p1_m06_fci_design_profile_v1.schema.json f4c7232c8307a27664cc38e2f726ad7df9d6c8b6471ddb9f13d9cab8a652025c
Schema e11_p1_m06_fci_question_profile_v1.schema.json d23a54dc432b3294659e51e661a2396c6cec41706020de6c78bbde2b5268b962
Schema e11_p1_m06_fci_method_config_v1.schema.json 6bf423b93b224b58a4f7033f2823209ade8c3b2b436f1812c6f2c9a6e7469402
Schema internal_scientific/e11_g01_discover_negative_diagnostics_draft1.schema.json ef186354b59f494d86bc7a0028bd36da1721f3ffa786dce620c70c7358adc370
Question, Config and synthetic diagnostics positive/negative controls PASS
Design binary schema True parser True
Design noncontiguous schema True parser True
Design missing schema False parser False
Design duplicate schema False parser False
Design descending schema True parser False
Design fractional schema False parser False
Design decimal schema True parser False
Design exponent schema True parser False
Design boolean schema False parser False
Design string schema False parser False
Design overflow schema True parser False
Design ordinary_continuous schema True parser True
Design continuous_with_codes schema False parser False
JCS vector SHA256 ba1e4349d3bf2ff6a055eab1f802762164e3ef05ff4873c6cabfdf883dd9eaec
JCS-01 43258cff783fe7036d8a43033f830adfc60ec037382473548ac742b888292777
JCS-02 fb4b9242c68ddb389a89f1c29290dacc45fe8856e495f8dfeb924208564fd66c
JCS-03 2f16b8477146a1b2ba7d6bb7cf7c9979c191cc2838a107dbf5f0d920b4cb3ba1
JCS-04 6a547588c4055916e090ed61467326046dd52810679d03bfb84d862a7123522e
JCS-05 705f738a525b8cfabf278db1bdb8fa3a0097e3687820d26803274d05cf0d5a0e
JCS-06 6830f6845782b6844062beda598a7f64a53b32263ad5213e26726c5519415ce3
JCS-07 52b750f422a4624687ca1a14d19c97b40bc7678a129cce462934c47b3227966a
JCS-N01 rejected
JCS-N01 rejected
JCS-N01 rejected
JCS-N02 JSON rejected
JCS-N02 YAML rejected
JCS-N03 rejected
JCS-N04 rejected
JCS-N05 rejected
JCS-N06 NFC/NFD remain distinct
JCS-N07 rejected
FCI backend FciRuntimeObservation(distribution_version='0.1.4.8', api_signature_hash='fb317b20b82d6490b5765b808de14b8847157b10698cd34683e47eba0b63f5d1', reason=None) signature (dataset: 'ndarray', independence_test_method: 'str' = 'fisherz', alpha: 'float' = 0.05, depth: 'int' = -1, max_path_length: 'int' = -1, verbose: 'bool' = False, background_knowledge: 'BackgroundKnowledge | None' = None, show_progress: 'bool' = True, node_names=None, **kwargs) -> 'Tuple[Graph, List[Edge]]'
```

## 実バンドルの公開 Schema

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate/src:/tmp/e11-g01-nov29-schema /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python -u /tmp/e11-g01-20261129-probes/e11_g01_trial01_independent_wire_audit.py docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/23_api_interface_design/schema_drafts /mnt/wsl/workspace/repositories/causal-atelier/_tmp_work
```

Exit 0。

```text
{"run_id": "test-local", "technical_status": "COMPLETED", "science_acceptance": "NOT_EVALUATED", "manifest_relative_path": "runs/test-local/manifest.json"}
Actual wire study valid True schema SHA256 372413a7b1d952e662a15e884d6f274d27f1af5c8c252f6fe4a3f2d6de48a2e9
Actual wire status valid True schema SHA256 9d170ecca2bf25bcfb3868d8616e18aa4d33bb788cc2e1e53e2aaa48bfaefe00
Actual wire manifest valid True schema SHA256 81cf594fe9cafe05443e1fa6a3e2e23036c21de6b73b0d876f7961194858de80
Actual wire graph valid True schema SHA256 28589e498fc87cd78ad70d751ca76830d1956a470a9a948ef86d113f4c084231
Actual wire commit_marker valid True schema SHA256 3667fdaba758c160e9ede090a9f46367f0da9591dfd00a76f1bcbb96373c7d55
```

## JCS 影響閉包

```bash
/mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python /tmp/e11-g01-20261129-impact.py
```

Exit 0。

```text
tracked Python source files 340 direct 11 indirect 6
direct src/ariadne/capabilities/causal/local_execution.py
indirect src/ariadne/capabilities/causal/method_registry.py
direct src/ariadne/capabilities/causal/ports/manifest_factory.py
direct src/ariadne/causal/discovery/contracts.py
direct src/ariadne/causal/discovery/graph_evidence.py
indirect src/ariadne/interfaces/cli/local_causal/command.py
direct src/ariadne/interfaces/cli/local_causal/config_decoder.py
direct src/ariadne/interfaces/cli/local_causal/manifest.py
indirect src/ariadne/interfaces/cli/local_causal/manifest_factory.py
direct src/ariadne/interfaces/cli/local_causal/manifest_reader.py
direct src/ariadne/interfaces/cli/local_causal/privacy.py
direct src/ariadne/interfaces/cli/local_causal/publication.py
direct src/ariadne/interfaces/cli/local_causal/study.py
direct src/ariadne/scientific/causal_methods/discovery.py
indirect src/ariadne/scientific/causal_methods/fci_eligibility.py
indirect src/ariadne/scientific/ports/capability.py
indirect src/ariadne/scientific/ports/causal.py
unchanged uv.lock 2b83110e86b26b7969fbddf8f98a727370ae19f7
unchanged pyproject.toml 85d7609116615f6de96258ba1594d3c53a1f5f3c
unchanged tests/product 650663a52557043f628d307ada99a16789b735fb
unchanged tests/scientific 9d8064a5bd4ef4adabd728bceabb315e953d6a83
unchanged frontend ab96281278c79c8626e66e72cb9116d24b9f3c1a
```

## 独立数理参照と context-independent JCS

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate/src:/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python /tmp/e11-g01-20261129-oracle.py
```

Exit 0。

```text
full latent DAG faithfulness Gaussian+binary 24 pair/conditioning cases per DGP
{"case": "common JCS context independence", "value": {"alpha": 0.123456789}, "default": ["{\"alpha\":0.123456789}", "55968803059efe675dcd30f924acdb2ab19a2cb9e6061cd18ed4feea0c2e9231"], "decimal_precision_6": ["{\"alpha\":0.123456789}", "55968803059efe675dcd30f924acdb2ab19a2cb9e6061cd18ed4feea0c2e9231"]}
{"case": "common JCS context independence", "value": {"coefficient": 0.123456789}, "default": ["{\"coefficient\":0.123456789}", "649e09e9976d86501a103fa48418ef5a26fc80d10056a78f86922b4b748beb46"], "decimal_precision_6": ["{\"coefficient\":0.123456789}", "649e09e9976d86501a103fa48418ef5a26fc80d10056a78f86922b4b748beb46"]}
```

## 補足 T2 Pilot（探索）

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate/src:/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 MPLCONFIGDIR=/tmp/e11-g01-nov29-mpl E11_DEPTH=-1 /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python -u /tmp/e11-g01-20261129-pilot.py warm
```

Exit 0。

```text
Gaussian oracle O ['2', '2', '0', '-3/7', '3', '3']
Gaussian oracle L ['6', '6', '0', '-18/19', '3', '3']
Gaussian oracle M ['2', '2/21', '4', '0', '10', '2']
Discrete oracle O mass ['9/40', '1/8', '1/40', '1/8', '1/8', '1/40', '1/8', '9/40'] determinants {'(0, 1, None)': '1/10', '(0, 1, 0)': '1/40', '(0, 1, 1)': '1/40', '(0, 2, None)': '0', '(0, 2, 0)': '-1/100', '(0, 2, 1)': '-1/100', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
Discrete oracle L mass ['43/200', '23/200', '7/200', '27/200', '27/200', '7/200', '23/200', '43/200'] determinants {'(0, 1, None)': '2/25', '(0, 1, 0)': '1/50', '(0, 1, 1)': '1/50', '(0, 2, None)': '0', '(0, 2, 0)': '-1/125', '(0, 2, 1)': '-1/125', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
Discrete oracle M mass ['81/200', '9/200', '1/200', '9/200', '9/200', '1/200', '9/200', '81/200'] determinants {'(0, 1, None)': '1/5', '(0, 1, 0)': '9/500', '(0, 1, 1)': '9/500', '(0, 2, None)': '4/25', '(0, 2, 0)': '0', '(0, 2, 1)': '0', '(1, 2, None)': '1/5', '(1, 2, 0)': '9/500', '(1, 2, 1)': '9/500'}
ENV Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.43 3.12.16 numpy 2.2.6 cpu affinity 12 OPENBLAS 1 OMP 1 ABI FciRuntimeObservation(distribution_version='0.1.4.8', api_signature_hash='fb317b20b82d6490b5765b808de14b8847157b10698cd34683e47eba0b63f5d1', reason=None)
{"child_peak_kib": 218944, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 94, "empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 1.0645024210000003, "cpu_p50": 0.0070112930000001406, "cpu_p95": 0.011019015050000002, "cpu_total": 1.8098659730000017, "depth": -1, "dgp": "O", "fixture_sha256": "10b126eb891885e7b6074374473c53703a9d4e0ec3203484095337159e5f69fd", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 225440, "wall_max": 1.0647960799997236, "wall_p50": 0.00703678050012968, "wall_p95": 0.011030096150807366, "wall_total": 1.8111809710007947}
{"child_peak_kib": 218944, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 96, "empty": 0, "exact_pag": 96, "exact_skeleton": 96, "false_positive": 4, "fn": 0, "fp": 4, "precision_one": 96, "recall_one": 100, "tp": 200}, "cpu_max": 0.08794729899999965, "cpu_p50": 0.015065453500000103, "cpu_p95": 0.022858773950000178, "cpu_total": 1.7634800060000013, "depth": -1, "dgp": "O", "fixture_sha256": "848b9f57c23a3ae14a022197bc124ea7a355020ba788d98ea40055b3bf752d04", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226720, "wall_max": 0.08797814399986237, "wall_p50": 0.015098524000677571, "wall_p95": 0.022870576349396286, "wall_total": 1.7657971160042507}
{"child_peak_kib": 218944, "ci": "chisq", "counts": {"all_compelled_arrowheads": 93, "empty": 0, "exact_pag": 93, "exact_skeleton": 96, "false_positive": 4, "fn": 0, "fp": 4, "precision_one": 96, "recall_one": 100, "tp": 200}, "cpu_max": 0.009502716000000078, "cpu_p50": 0.007373291499999546, "cpu_p95": 0.008999378800000457, "cpu_total": 0.7473480489999993, "depth": -1, "dgp": "O", "fixture_sha256": "4ec55dcd9f07d84f6335c3b158843b620e42328cfc56f1217cfb2f997956ff00", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227104, "wall_max": 0.009513987999525853, "wall_p50": 0.0073839514998326194, "wall_p95": 0.009018739950715827, "wall_total": 0.7484523030107084}
{"child_peak_kib": 218944, "ci": "chisq", "counts": {"all_compelled_arrowheads": 94, "empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.0751546249999997, "cpu_p50": 0.01668128199999863, "cpu_p95": 0.020976614750000344, "cpu_total": 1.857608313999993, "depth": -1, "dgp": "O", "fixture_sha256": "687738c6ec026640d56388a0aea827264912b3261632de63d0980f03e4927a2e", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227104, "wall_max": 0.07516353699975298, "wall_p50": 0.016691218999767443, "wall_p95": 0.02114859990042532, "wall_total": 1.859428198005844}
{"child_peak_kib": 218944, "ci": "gsq", "counts": {"all_compelled_arrowheads": 93, "empty": 0, "exact_pag": 93, "exact_skeleton": 96, "false_positive": 4, "fn": 0, "fp": 4, "precision_one": 96, "recall_one": 100, "tp": 200}, "cpu_max": 0.010304689999999894, "cpu_p50": 0.007087675500000223, "cpu_p95": 0.00879390725000002, "cpu_total": 0.727532476000011, "depth": -1, "dgp": "O", "fixture_sha256": "4ec55dcd9f07d84f6335c3b158843b620e42328cfc56f1217cfb2f997956ff00", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227104, "wall_max": 0.010314609000488417, "wall_p50": 0.007096831000126258, "wall_p95": 0.0088050960513101, "wall_total": 0.7289095249961974}
{"child_peak_kib": 218944, "ci": "gsq", "counts": {"all_compelled_arrowheads": 94, "empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.09839210800000053, "cpu_p50": 0.01612158350000037, "cpu_p95": 0.02073037099999978, "cpu_total": 1.8483178820000141, "depth": -1, "dgp": "O", "fixture_sha256": "687738c6ec026640d56388a0aea827264912b3261632de63d0980f03e4927a2e", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227104, "wall_max": 0.0984054250002373, "wall_p50": 0.016136425000695453, "wall_p95": 0.020759160899888218, "wall_total": 1.8496415349945892}
{"child_peak_kib": 218944, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 95, "empty": 0, "exact_pag": 95, "exact_skeleton": 95, "false_positive": 5, "fn": 0, "fp": 5, "precision_one": 95, "recall_one": 100, "tp": 200}, "cpu_max": 0.012600546999999906, "cpu_p50": 0.005776209499999574, "cpu_p95": 0.007764927199999327, "cpu_total": 0.5993132979999967, "depth": -1, "dgp": "L", "fixture_sha256": "c6695ea76101de4f816386a174ec71c5e2c6c93e50f9f40d2727a8e99648e07c", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227104, "wall_max": 0.012609811999936937, "wall_p50": 0.005781025500255055, "wall_p95": 0.007888490100413037, "wall_total": 0.6000495790049172}
{"child_peak_kib": 218944, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 93, "empty": 0, "exact_pag": 93, "exact_skeleton": 93, "false_positive": 7, "fn": 0, "fp": 7, "precision_one": 93, "recall_one": 100, "tp": 200}, "cpu_max": 0.07041339700000115, "cpu_p50": 0.011961935499999576, "cpu_p95": 0.014809823699999659, "cpu_total": 1.3222233500000087, "depth": -1, "dgp": "L", "fixture_sha256": "b228586be0dcd6938a5e71c280d07a0382e5b1f8b5427b5653240965a058060a", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.0705690169997979, "wall_p50": 0.01196808349868661, "wall_p95": 0.014819271299256798, "wall_total": 1.323320227986187}
{"child_peak_kib": 218944, "ci": "chisq", "counts": {"all_compelled_arrowheads": 92, "empty": 0, "exact_pag": 92, "exact_skeleton": 93, "false_positive": 7, "fn": 0, "fp": 7, "precision_one": 93, "recall_one": 100, "tp": 200}, "cpu_max": 0.06386415799999945, "cpu_p50": 0.006378043999999861, "cpu_p95": 0.008136186249998898, "cpu_total": 0.7134070780000084, "depth": -1, "dgp": "L", "fixture_sha256": "0ec9622feb23cd4ea0997bbec519cd137c30dbae65a5e8459a284906d8f8c71e", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.06388256399986858, "wall_p50": 0.006383451499459625, "wall_p95": 0.008143871550055335, "wall_total": 0.7139804290000029}
{"child_peak_kib": 218944, "ci": "chisq", "counts": {"all_compelled_arrowheads": 95, "empty": 0, "exact_pag": 95, "exact_skeleton": 95, "false_positive": 5, "fn": 0, "fp": 5, "precision_one": 95, "recall_one": 100, "tp": 200}, "cpu_max": 0.07150176999999935, "cpu_p50": 0.015732458999999643, "cpu_p95": 0.01968172394999934, "cpu_total": 1.7084108999999987, "depth": -1, "dgp": "L", "fixture_sha256": "c569a35c2d0ff57371d163cfd62d35f6a535460884b0a446aa3bd80b6aedf073", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.07152643900008115, "wall_p50": 0.015738303000034648, "wall_p95": 0.01968853590051367, "wall_total": 1.709334809005668}
{"child_peak_kib": 218944, "ci": "gsq", "counts": {"all_compelled_arrowheads": 92, "empty": 0, "exact_pag": 92, "exact_skeleton": 93, "false_positive": 7, "fn": 0, "fp": 7, "precision_one": 93, "recall_one": 100, "tp": 200}, "cpu_max": 0.06046102800000064, "cpu_p50": 0.006392474999999287, "cpu_p95": 0.008037856700001456, "cpu_total": 0.7041457530000059, "depth": -1, "dgp": "L", "fixture_sha256": "0ec9622feb23cd4ea0997bbec519cd137c30dbae65a5e8459a284906d8f8c71e", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.06047030999980052, "wall_p50": 0.0063969789998736815, "wall_p95": 0.008045650300755368, "wall_total": 0.704706966993399}
{"child_peak_kib": 218944, "ci": "gsq", "counts": {"all_compelled_arrowheads": 95, "empty": 0, "exact_pag": 95, "exact_skeleton": 95, "false_positive": 5, "fn": 0, "fp": 5, "precision_one": 95, "recall_one": 100, "tp": 200}, "cpu_max": 0.07959318400000015, "cpu_p50": 0.01588794249999914, "cpu_p95": 0.017989339049999397, "cpu_total": 1.7196138730000037, "depth": -1, "dgp": "L", "fixture_sha256": "c569a35c2d0ff57371d163cfd62d35f6a535460884b0a446aa3bd80b6aedf073", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.07978636200095934, "wall_p50": 0.015893560500444437, "wall_p95": 0.01799951739994867, "wall_total": 1.7206877210046514}
{"child_peak_kib": 218944, "ci": "fisherz", "counts": {"empty": 0, "exact_pag": 90, "exact_skeleton": 90, "false_positive": 10, "fn": 0, "fp": 10, "precision_one": 90, "recall_one": 100, "tp": 200}, "cpu_max": 0.06034842700000098, "cpu_p50": 0.005582358499999884, "cpu_p95": 0.007214993950001159, "cpu_total": 0.6273365910000024, "depth": -1, "dgp": "M", "fixture_sha256": "600ff32cc8ec25a7fa37f68f098f3bab8e2ffe95e2e5b9292b404c482d3875e2", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.060368445001586224, "wall_p50": 0.005587054501120292, "wall_p95": 0.007223815848465165, "wall_total": 0.6278775029932149}
{"child_peak_kib": 218944, "ci": "fisherz", "counts": {"empty": 0, "exact_pag": 96, "exact_skeleton": 96, "false_positive": 4, "fn": 0, "fp": 4, "precision_one": 96, "recall_one": 100, "tp": 200}, "cpu_max": 0.07196589300000156, "cpu_p50": 0.01216425550000011, "cpu_p95": 0.014419735450002767, "cpu_total": 1.346735519999978, "depth": -1, "dgp": "M", "fixture_sha256": "a7d5ba39accabdc334318cddac20d600907274be26897bbe42950441fb296334", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.07197225900017656, "wall_p50": 0.012172631500106945, "wall_p95": 0.014464459099508529, "wall_total": 1.3478180500042072}
{"child_peak_kib": 218944, "ci": "chisq", "counts": {"failure": 100, "failure_UNSUPPORTED_COMBINATION": 100, "false_positive": 100}, "cpu_max": 0.005851227000000847, "cpu_p50": 0.002715768499999882, "cpu_p95": 0.00387985259999688, "cpu_total": 0.2859200759999858, "depth": -1, "dgp": "M", "fixture_sha256": "74ab75168cb10409d1f3b5036fa8b7a986dac62acb672b7ab46d400c9a0099f8", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.0058614710014808225, "wall_p50": 0.002723587999753363, "wall_p95": 0.0038877065499036685, "wall_total": 0.2871340070014412}
{"child_peak_kib": 218944, "ci": "chisq", "counts": {"empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.07886445000000109, "cpu_p50": 0.015806673499998425, "cpu_p95": 0.018136732299997682, "cpu_total": 1.7566005790000006, "depth": -1, "dgp": "M", "fixture_sha256": "6f38e0d530868b2c65823194d586db84d5235238a05f3bbf2ade22b06017bb0e", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.07908455400138337, "wall_p50": 0.015813575000720448, "wall_p95": 0.01814738740085886, "wall_total": 1.7577137510033936}
{"child_peak_kib": 218944, "ci": "gsq", "counts": {"failure": 100, "failure_UNSUPPORTED_COMBINATION": 100, "false_positive": 100}, "cpu_max": 0.005785588000001951, "cpu_p50": 0.002747525000000195, "cpu_p95": 0.0037971428000009404, "cpu_total": 0.2971655010000127, "depth": -1, "dgp": "M", "fixture_sha256": "74ab75168cb10409d1f3b5036fa8b7a986dac62acb672b7ab46d400c9a0099f8", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.00579937099973904, "wall_p50": 0.0027517084999999497, "wall_p95": 0.0038030555497243763, "wall_total": 0.297784855005375}
{"child_peak_kib": 218944, "ci": "gsq", "counts": {"empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.07005046699999795, "cpu_p50": 0.01593268299999906, "cpu_p95": 0.019601378099999244, "cpu_total": 1.7604392769999961, "depth": -1, "dgp": "M", "fixture_sha256": "6f38e0d530868b2c65823194d586db84d5235238a05f3bbf2ade22b06017bb0e", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227232, "wall_max": 0.07005977600056212, "wall_p50": 0.015947844000947953, "wall_p95": 0.019610122651192795, "wall_total": 1.7614861249949172}
```

## BK hazard と潜在不可識別性の追補

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate/src:/mnt/wsl/workspace/repositories/causal-atelier/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 MPLCONFIGDIR=/tmp/e11-g01-nov29-mpl /mnt/wsl/workspace/repositories/causal-atelier/.venv/bin/python -u /tmp/e11-g01-271-science.py
```

Exit 0。

```text
010 provisional analytic reference endpoint pairs {('X', 'M'): ('CIRCLE', 'ARROW'), ('M', 'Z'): ('ARROW', 'CIRCLE')} MAG class leaf marks [('TAIL', 'TAIL'), ('TAIL', 'ARROW'), ('ARROW', 'TAIL'), ('ARROW', 'ARROW')]
010 observed-collider population covariance [[1, 2, 0], [2, 14, 3], [0, 3, 1]] conditional X,Z given M -0.42857142857142855
010 exploratory T2 observed-collider replicates 100 n 512 seeds range(73000, 73100) fit seconds total 0.21 max 0.051 fixture sha256 9abdab6c030d429b8f6f828b44c07ed080c16a754b057b0b7f9eb79e815c7aae counts {'true_positive_edges': 200, 'false_positive_edges': 7, 'false_negative_edges': 0, 'exact_skeleton': 93, 'exact_pag': 93, 'empty_predictions': 0, 'CIRCLE_matches': 200, 'ARROW_matches': 186}
010 latent-collider population covariance [[5, 6, 0], [6, 19, 3], [0, 3, 1]] conditional X,Z given M -0.9473684210526315
010 exploratory T2 latent-collider replicates 100 n 512 seeds range(73000, 73100) fit seconds total 0.163 max 0.003 fixture sha256 966a9cc36a2ffd00937e37e76c33bc70ef6c86397acebb6ea0120675dfe0f084 counts {'true_positive_edges': 200, 'false_positive_edges': 6, 'false_negative_edges': 0, 'exact_skeleton': 94, 'exact_pag': 94, 'empty_predictions': 0, 'CIRCLE_matches': 200, 'ARROW_matches': 188}
011 latent/direct identical covariance [[2.0, 1.0], [1.0, 2.0]]
011 independently allowed ancestral complete graphs 13 Z endpoint options TAIL/ARROW backend produces {'Z': 'TAIL', 'Y': 'ARROW'} extra stdout lines 3 FCI.py sha256 8f0f14f9d31847efa30fa056a162f1f9d21d07595880c1ad2b099ec11e544ead
```

## 旧 Pilot との差分照合

```text
Same fixture digests and outcome counts on all 18 historical pilot cells
O fisherz 2048 96 0
O chisq 2048 94 0
O gsq 2048 94 0
L fisherz 2048 93 0
L chisq 2048 95 0
L gsq 2048 95 0
M fisherz 2048 96 0
M chisq 2048 94 0
M gsq 2048 94 0
Effective pinned FCI source 8f0f14f9d31847efa30fa056a162f1f9d21d07595880c1ad2b099ec11e544ead
```

## 再現コード e11-g01-20261129-cross.py

SHA-256 `32811baf21625d563a668befb64e6f3e724f618e7a6220093c150cb684df1d32`。同名の一時パスに保存して上記のコマンドを再現できる。

```python
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import subprocess
import sys

old,new,scratch=map(Path,sys.argv[1:])
unit=r'''
from contextlib import nullcontext
from decimal import Context, Inexact, Rounded, ROUND_UP, localcontext
import hashlib
import json
import sys
from pathlib import Path
from ariadne.interfaces.cli.local_causal import command
from ariadne.interfaces.cli.local_causal.manifest_reader import LocalManifestReader
from ariadne.shared.local_fs import TrustedLocalRoot
from ariadne.shared.content_ref import ContractViolation
from tests.enhancement.enh_e11.g01.integration.test_local_cli import _inputs, RUN

path=Path(sys.argv[1])
action=sys.argv[2]
conf=path/"study.json"
if action=="generate":
    conf=_inputs(path)
    payload=json.loads(conf.read_bytes())
    payload["method"]["config"]["alpha"]=0.123456789
    conf.write_text(json.dumps(payload))
ctx=Context(prec=1,rounding=ROUND_UP,Emin=-2,Emax=2)
ctx.traps[Inexact]=ctx.traps[Rounded]=True
with localcontext(ctx) if action!="generate" else nullcontext():
    if action=="corrupt":
        try:
            with TrustedLocalRoot.open(path,allowed_directory=path) as root:
                LocalManifestReader().read_run(root,RUN)
        except ContractViolation as e:
            assert e.reason.code=="ARTIFACT_HASH_MISMATCH", e
            print(e.reason.code)
        else:
            raise AssertionError("invalid legacy bytes accepted")
    else:
        assert command.main(["--config",str(conf),"--output-root",str(path),"--json"])==(5 if action=="conflict" else 0)
        if action!="conflict":
            with TrustedLocalRoot.open(path,allowed_directory=path) as root:
                assert LocalManifestReader().read_run(root,RUN).run_id==RUN
'''
def run(cwd,path,action):
    env={**os.environ,"PYTHONPATH":f"{cwd/'src'}:{cwd}","PYTHONDONTWRITEBYTECODE":"1"}
    result=subprocess.run([sys.executable,"-c",unit,str(path),action],cwd=cwd,env=env,capture_output=True,text=True)
    print(action,result.returncode,result.stdout.strip(),result.stderr.strip(),flush=True)
    assert result.returncode==0
    return result.stdout

def hashes(files):
    return {x:hashlib.sha256(data).hexdigest() for x,data in files.items()}

with TemporaryDirectory(dir=scratch,prefix="e11-nov29-old-bundle-") as td:
    path=Path(td)
    run(old,path,"generate")
    run_folder=next((path/"runs").iterdir())
    def snap(): return {p.name:p.read_bytes() for p in run_folder.iterdir()}
    initial=snap()
    assert set(initial)=={"_COMMITTED.json","study.json","status.json","manifest.json","graph.json"}
    checked=hashes(initial)
    manifest=json.loads(initial["manifest.json"])
    marker=json.loads(initial["_COMMITTED.json"])
    graph=json.loads(initial["graph.json"])
    assert manifest["runtime"]["repo_commit"]=="72bcd6acaab6caf48827bf2bb6cd5e249afd658b"
    assert b'"alpha":0.123456789' in initial["study.json"]
    assert marker["manifest_sha256"]==checked["manifest.json"]
    assert marker["request_hash"]==manifest["request_hash"]==checked["study.json"]
    assert manifest["lineage"]["graph"]["sha256"]==checked["graph.json"]
    assert all(a["sha256"]==checked[a["key"]] for a in manifest["artifacts"])
    print("original physical hashes",json.dumps(checked,sort_keys=True),"Graph semantic",graph["content_hash"])
    assert json.loads(run(new,path,"reuse"))["technical_status"]=="COMPLETED"
    assert initial==snap()
    study=json.loads((path/"study.json").read_bytes())
    study["method"]["config"]["alpha"]=0.123456781
    (path/"study.json").write_text(json.dumps(study))
    assert json.loads(run(new,path,"conflict"))["reason_code"]=="RUN_ID_CONFLICT"
    assert initial==snap()
    (run_folder/"study.json").write_bytes(initial["study.json"].replace(b"0.123456789",b"0.123457"))
    corrupted=snap()
    assert corrupted!=initial
    run(new,path,"corrupt")
    assert corrupted==snap()

```

## 再現コード e11-g01-20261129-guard.py

SHA-256 `f05cdf157b8be1c03740d17dae4025751f3a02538dd73cb018775e23f90a5903`。同名の一時パスに保存して上記のコマンドを再現できる。

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import ast, os, subprocess, sys, tarfile
from io import BytesIO

root,new,old,guard,jcs_test=map(str,sys.argv[1:])
def pytest(cwd, argv, import_root):
    env={**os.environ,"PYTHONDONTWRITEBYTECODE":"1","PYTHONPATH":str(Path(import_root)/"src")+":"+cwd}
    process=subprocess.run([sys.executable,"-m","pytest","-p","no:cacheprovider","-q","--tb=short",argv],cwd=cwd,
                           env=env,text=True,capture_output=True)
    print("pytest",cwd,argv,"exit",process.returncode,process.stdout,process.stderr,flush=True)
    assert process.returncode==1
    return process.stdout
with TemporaryDirectory(dir=Path(root)/"_tmp_work",prefix="e11-nov29-regression-baseline-") as directory:
    archive=subprocess.check_output(["git","-C",root,"archive","ff38f224","src","tests","pyproject.toml","uv.lock"])
    with tarfile.open(fileobj=BytesIO(archive)) as tar:
        tar.extractall(directory,filter="data")
    s=pytest(directory,guard,directory)
    assert 'assert dependency not in project_config' in s and 'lightgbm>=4.7.0,<4.8' in s
s=pytest(new,guard,new)
assert 'assert dependency not in project_config' in s and 'lightgbm>=4.7.0,<4.8' in s

# Same counterexample control against the old source; run outside candidate conftest.
unit="""from decimal import localcontext
from ariadne.shared.serialization import jcs
with localcontext() as c:
 c.prec=6
 result=jcs.canonical_bytes({"alpha":0.123456789})
 print(result,jcs.digest({"alpha":0.123456789}))
 assert result==b'{"alpha":0.123456789}'
"""
for expected,cwd in ((1,old),(0,new)):
    env={**os.environ,"PYTHONPATH":str(Path(cwd)/"src"),"PYTHONDONTWRITEBYTECODE":"1"}
    proc=subprocess.run([sys.executable,"-c",unit],cwd=cwd,env=env,text=True,capture_output=True)
    print("counterexample",cwd,"exit",proc.returncode,proc.stdout,proc.stderr,flush=True)
    assert proc.returncode==expected

```

## 再現コード e11-g01-20261129-impact.py

SHA-256 `b00125c8fda8ad8344c098b5e78bf9017365c30565ee22a34696986c7669a260`。同名の一時パスに保存して上記のコマンドを再現できる。

```python
import ast
from collections import defaultdict
import importlib.util
from pathlib import Path
import subprocess
import sys

def git(*args):
    return subprocess.check_output(["git",*args],text=True).strip()
paths=[Path(p) for p in git("ls-files","src/ariadne").splitlines() if p.endswith(".py")]
modules={}
for p in paths:
    name=".".join(p.relative_to("src").with_suffix("").parts)
    modules[name.removesuffix(".__init__")]=p
graph=defaultdict(set)
for name,p in modules.items():
    namespace=name if p.name=="__init__.py" else name.rpartition(".")[0]
    for node in ast.walk(ast.parse(p.read_bytes())):
        if isinstance(node,ast.Import):
            graph[name].update(x.name for x in node.names)
        elif isinstance(node,ast.ImportFrom):
            imported=node.module or ""
            if node.level:
                imported=importlib.util.resolve_name("."*node.level+imported,namespace)
            graph[name].add(imported)
            graph[name].update(f"{imported}.{x.name}" for x in node.names)
jcs="ariadne.shared.serialization.jcs"
direct={m for m,deps in graph.items() if jcs in deps}
affected=set(direct)|{jcs}
while True:
    more={m for m,deps in graph.items() if deps & affected}-affected
    if not more:
        break
    affected|=more
print("tracked Python source files",len(paths),"direct",len(direct),"indirect",len(affected-direct-{jcs}))
for m in sorted(affected-{jcs}):
    print("direct" if m in direct else "indirect",modules[m])
assert not any(m.startswith(("ariadne.product.","ariadne.infrastructure.")) for m in affected)
for path in ("uv.lock","pyproject.toml","tests/product","tests/scientific","frontend"):
    assert git("rev-parse",f"HEAD:{path}")==git("rev-parse",f"72bcd6ac:{path}")
    print("unchanged",path,git("rev-parse",f"HEAD:{path}"))

```

## 再現コード e11-g01-20261129-pilot.py

SHA-256 `f4ead1110aed9fb55491a0bda075cba454454124717091a3b5302b154105c743`。同名の一時パスに保存して上記のコマンドを再現できる。

```python
import contextlib
from fractions import Fraction as F
from dataclasses import replace
import hashlib
import importlib.util
import io
import itertools as it
import json
import os
import platform
import resource
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
from ariadne.scientific.causal_methods import _fci_worker

sha="ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96"
def git(*args):
    return subprocess.check_output(["git",*args],text=True).strip()
assert git("rev-parse",f"{sha}:src")==git("rev-parse","HEAD:src")
assert git("rev-parse",f"{sha}:tests")==git("rev-parse","HEAD:tests")
assert not git("status","--porcelain")
assert sys.version_info[:2]==(3,12)

spec=importlib.util.spec_from_file_location("f",Path("tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py"))
fx=importlib.util.module_from_spec(spec)
spec.loader.exec_module(fx)
probe=fx.FciBackend().probe()
assert probe.reason is None
root=2026112501
depth=int(os.environ.get("E11_DEPTH","0"))
names=fx.NAMES
x,m,z=names
pairs=list(it.combinations(range(3),2))
def key_marks(a,ma,b,mb):
    return (a,b,ma,mb) if a<b else (b,a,mb,ma)
oracle={"N":set(),
    "O":{key_marks(x,"CIRCLE",m,"ARROW"),key_marks(z,"CIRCLE",m,"ARROW")},
    "L":{key_marks(x,"CIRCLE",m,"ARROW"),key_marks(z,"CIRCLE",m,"ARROW")},
    "M":{key_marks(x,"CIRCLE",m,"CIRCLE"),key_marks(z,"CIRCLE",m,"CIRCLE")},
}
cov={"O":np.array([[1,2,0],[2,14,3],[0,3,1]]),
     "L":np.array([[5,6,0],[6,19,3],[0,3,1]]),
     "M":np.array([[1,2,4],[2,5,10],[4,10,21]])}
for d,c in cov.items():
    pattern=[]
    assert np.linalg.eigvalsh(c)[0]>0
    for a,b in pairs:
        k=3-a-b
        pattern.extend([F(int(c[a,b])),F(int(c[a,b]))-F(int(c[a,k]*c[b,k]),int(c[k,k]))])
    assert [idx for idx,r in enumerate(pattern) if r==0]==([3] if d=="M" else [2])
    print("Gaussian oracle",d,list(map(str,pattern)),flush=True)

def prob(value,p):
    return p if value else 1-p
for d in ("O","L","M"):
    mass={}
    for a,b,c in it.product((0,1),repeat=3):
        if d=="O":
            mass[a,b,c]=F(1,4)*prob(b,F(1+4*a+4*c,10))
        elif d=="M":
            mass[a,b,c]=F(1,2)*prob(b,F(1+8*a,10))*prob(c,F(1+8*b,10))
        else:
            mass[a,b,c]=F(1,4)*sum(prob(a,F(1+8*h,10))*prob(b,F(1+4*h+4*c,10)) for h in (0,1))
    assert sum(mass.values())==1 and min(mass.values())>0
    determinants={}
    for i,j in pairs:
        k=3-i-j
        for value in (None,0,1):
            cells={(u,v):sum(p for row,p in mass.items() if (row[i],row[j])==(u,v)
                             and (value is None or row[k]==value)) for u,v in it.product((0,1),repeat=2)}
            determinants[str((i,j,value))]=cells[0,0]*cells[1,1]-cells[0,1]*cells[1,0]
    assert [key for key,det in determinants.items() if det==0]==(["(0, 2, 0)","(0, 2, 1)"] if d=="M" else ["(0, 2, None)"])
    print("Discrete oracle",d,"mass",list(map(str,mass.values())),"determinants",{k:str(v) for k,v in determinants.items()},flush=True)

def seed_words(campaign,d,kind,n,rep,role):
    key=f"G01-T2-v1|{root}|{campaign}|{d}|{kind}|{n}|{rep}|{role}".encode()
    return np.frombuffer(hashlib.sha256(key).digest(),dtype="<u4").tolist()

def data(campaign,d,kind,n,rep):
    rng=np.random.Generator(np.random.PCG64DXSM(np.random.SeedSequence(seed_words(campaign,d,kind,n,rep,"data"))))
    if kind=="G":
        u,v,e,l=rng.normal(size=(4,n))
        if d=="N": cols=(u,v,e)
        if d=="O": cols=(u,2*u+3*v+e,v)
        if d=="L": cols=(2*u+e,3*u+3*v+l,v)
        if d=="M": cols=(u,2*u+v,2*(2*u+v)+e)
    else:
        a,b,c,e=rng.random(size=(4,n))
        z=(b<.5).astype(int)
        if d=="N":
            cols=((a<.5).astype(int),(c<.5).astype(int),z)
        elif d=="O":
            x=(a<.5).astype(int)
            cols=(x,(c<.1+.4*x+.4*z).astype(int),z)
        elif d=="M":
            x=(a<.5).astype(int)
            m=(c<.1+.8*x).astype(int)
            cols=(x,m,(e<.1+.8*m).astype(int))
        else:
            h=(a<.5).astype(int)
            cols=((c<.1+.8*h).astype(int),(e<.1+.4*h+.4*z).astype(int),z)
    return np.array(cols).T.tolist()

class InProcessWorker:
    def fit(self,request,values):
        profile=request.study.to_payload()["method"]["config"]["indep_test"]
        wire={"action":"fit","config":request.study.to_payload()["method"]["config"],
              "rows":values.tolist(),"columns":list(request.columns),"version":probe.distribution_version,
              "api_signature_hash":probe.api_signature_hash,"seed":None}
        with contextlib.redirect_stdout(io.StringIO()):
            return _fci_worker._run(wire)

def cpu():
    return time.process_time()+sum(getattr(resource.getrusage(resource.RUSAGE_CHILDREN),f"ru_{t}time") for t in ("u","s"))

def run_cell(d,ci,n,reps,mode):
    backend=fx.FciBackend if mode=="cold" else InProcessWorker
    registry=fx._registry(probe,backend)
    dispatcher=fx.LocalDiscoveryDispatcher(registry)
    counts=Counter()
    cs=[]
    ws=[]
    dataset_hash=hashlib.sha256()
    for rep in range(reps):
        start_cpu,start_wall=cpu(),time.perf_counter()
        rows=data(mode,d,"G" if ci=="fisherz" else "D",n,rep)
        dataset_hash.update(np.asarray(rows,dtype="<f8" if ci=="fisherz" else "<i8").tobytes())
        sink=fx.Sink()
        ref=oracle[d]
        ref_edges={edge[:2] for edge in ref}
        try:
            req=fx._request(ci,rows,registry,domains=None if ci=="fisherz" else ((0,1),)*3)
            if depth!=0:
                study=req.study.to_payload()
                study["method"]["config"].update(depth=depth,max_path_length=depth)
                decoded=fx.StrictLocalConfigDecoder().decode(fx.jcs.canonical_bytes(study),declared_format="json")
                req=replace(req,capability_request=replace(req.capability_request,study=decoded),decode_dataset=fx.decode_fixture_dataset)
            result=dispatcher.discover(req,sink=sink)
            assert result.graph.nodes==names and set(sink.writes)=={"graph.json"}
            obs={key_marks(e.source,e.source_mark,e.target,e.target_mark) for e in result.graph.edges}
            predicted={edge[:2] for edge in obs}
            tp=len(ref_edges&predicted)
            counts.update(precision_one=bool(predicted) and predicted<=ref_edges,recall_one=ref_edges<=predicted,
                          false_positive=bool(predicted-ref_edges),exact_pag=obs==ref,exact_skeleton=predicted==ref_edges,
                          tp=tp,fp=len(predicted-ref_edges),fn=len(ref_edges-predicted),empty=not predicted)
            if d in ("O","L"):
                arrow_points={(a if l=="ARROW" else b, (a,b)) for a,b,l,r in ref}
                got={(a,(a,b)) for a,b,l,r in obs if l=="ARROW"}|{(b,(a,b)) for a,b,l,r in obs if r=="ARROW"}
                counts["all_compelled_arrowheads"]+=arrow_points<=got
        except fx.ContractViolation as e:
            counts["failure"]+=1
            counts["failure_"+e.reason.code]+=1
            counts["false_positive"]+=1
        cs.append(cpu()-start_cpu)
        ws.append(time.perf_counter()-start_wall)
    return dict(dgp=d,ci=ci,n=n,reps=reps,path=mode,depth=depth,counts=dict(counts),fixture_sha256=dataset_hash.hexdigest(),
                cpu_total=sum(cs),wall_total=sum(ws),cpu_p50=float(np.median(cs)),cpu_p95=float(np.quantile(cs,.95)),
                cpu_max=max(cs),wall_p50=float(np.median(ws)),wall_p95=float(np.quantile(ws,.95)),wall_max=max(ws),
                self_peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                child_peak_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)

print("ENV",platform.platform(),sys.version.split()[0],"numpy",np.__version__,"cpu affinity",len(os.sched_getaffinity(0)),
      "OPENBLAS",os.environ.get("OPENBLAS_NUM_THREADS"),"OMP",os.environ.get("OMP_NUM_THREADS"),"ABI",probe,flush=True)
mode=sys.argv[1]
runs=[(d,ci,n,100) for d in ("O","L") for ci in ("fisherz","chisq","gsq") for n in (512,2048)]
runs += [("M",ci,n,100) for ci in (("fisherz",) if depth==0 else ("fisherz","chisq","gsq")) for n in (512,2048)]
if mode=="cold":
    runs=[(d,ci,2048,4) for d in (("O","L") if depth==0 else ("O","L","M")) for ci in ("fisherz","chisq","gsq")]
if mode=="null":
    runs=[("N",ci,2048,100) for ci in ("fisherz","chisq","gsq")]
for args in runs:
    print(json.dumps(run_cell(*args,mode),sort_keys=True),flush=True)

```

## 再現コード e11-g01-20261129-oracle.py

SHA-256 `08683ef321f12abc50adce86be72af6eee174f009926ed5cbb6986743043f8dd`。同名の一時パスに保存して上記のコマンドを再現できる。

```python
from fractions import Fraction as F
from itertools import product,combinations
from decimal import localcontext
import json
from ariadne.shared.serialization import jcs

def inv(x):
    n=len(x)
    x=[[F(a) for a in row]+[F(i==j) for j in range(n)] for i,row in enumerate(x)]
    for i in range(n):
        k=next(k for k in range(i,n) if x[k][i])
        x[i],x[k]=x[k],x[i]
        p=x[i][i]
        x[i]=[v/p for v in x[i]]
        for j in range(n):
            if j!=i:
                p=x[j][i]
                x[j]=[a-p*b for a,b in zip(x[j],x[i])]
    return [row[n:] for row in x]

def exact_ci(c,i,j,s):
    v=c[i][j]
    if s:
        precision=inv([[c[k][l] for l in s] for k in s])
        v-=sum(c[i][k]*precision[a][b]*c[l][j] for a,k in enumerate(s) for b,l in enumerate(s))
    return v==0

def mass_ci(m,i,j,s):
    for levels in product((0,1),repeat=len(s)):
        c=[sum(p for row,p in m.items() if row[i]==a and row[j]==b
               and all(row[k]==v for k,v in zip(s,levels))) for a,b in product((0,1),repeat=2)]
        if c[0]*c[3]!=c[1]*c[2]:
            return False
    return True

# The full latent DAG is a tree. Its unique path is open iff all noncolliders
# are unconditioned and the path collider M is conditioned. M has no descendants.
nodes=("X","M","Z","H")
idx={n:i for i,n in enumerate(nodes)}
# Rows of coefficients in exogenous coordinates H, Z, noise-X, noise-M.
coef=((2,0,1,0),(3,3,0,1),(0,1,0,0),(1,0,0,0))
cov=[[sum(a*b for a,b in zip(x,y)) for y in coef] for x in coef]
paths={("X","M"):("H",),("X","Z"):("H","M"),("X","H"):(),
       ("M","Z"):(),("M","H"):(),("Z","H"):("M",)}
def prob(d,p): return p if d else 1-p
mass={(x,m,z,h):F(1,4)*prob(x,F(1+8*h,10))*prob(m,F(1+4*h+4*z,10))
      for x,m,z,h in product((0,1),repeat=4)}
count=0
for (a,b),internal in paths.items():
    remainder=tuple(x for x in nodes if x not in (a,b))
    for n in range(3):
        for s in combinations(remainder,n):
            separated=any((p=="M" and p not in s) or (p!="M" and p in s) for p in internal)
            assert exact_ci(cov,idx[a],idx[b],[idx[p] for p in s])==separated,(a,b,s)
            assert mass_ci(mass,idx[a],idx[b],[idx[p] for p in s])==separated,(a,b,s)
            count+=1
print("full latent DAG faithfulness Gaussian+binary",count,"pair/conditioning cases per DGP")
for key in ("alpha","coefficient"):
    value={key:0.123456789}
    before=(jcs.canonical_bytes(value).decode(),jcs.digest(value))
    with localcontext() as context:
        context.prec=6
        after=(jcs.canonical_bytes(value).decode(),jcs.digest(value))
    assert before==after
    print(json.dumps(dict(case="common JCS context independence",value=value,default=before,decimal_precision_6=after)))

```
