# ENH-E11 G01 Trial 01 Implementation Completion Report

> **Document class:** Evidence Artifact
> **Self-containment:** MUST for own responsibility.

- Project: Ariadne
- Enhancement: ENH-E11
- Gate: G01
- Trial: 01
- Execution Mode: WORK_PACKAGE
- Status: READY_FOR_TEST
- Execution status: READY_FOR_TEST
- Candidate state: READY_FOR_TEST
- Starting commit: `bf7f78acbd13c7f420726fcb600ff155b286362b`
- Fixed Trial Candidate SHA: `ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96`
- Historical Fixed Trial Candidate SHA: `72bcd6acaab6caf48827bf2bb6cd5e249afd658b`
- 06 Contract: [G01 06](../../../10_enhance_instruction/G01/06_Ariadne_ENH-E11_G01_implementation_instruction.md)
- P00 Plan: N/A
- Applicable 08 Remediation: NONE
- Previous Failed Candidate SHA: N/A
- Completion responsibility: WORK_PACKAGE_CANDIDATE_ASSEMBLY
- Timestamp: 2026-11-29T07:40:01+09:00

## 1. Candidate summary

AMD-E11-G01-P01-003 の S09-JCS-01 修正を含む置換候補を G01 / Trial 01 の独立検証へ引き渡す。修正後の完全 SHA を実 Linux ext4 にチェックアウトして必須回帰274件を再実行した。旧候補が公開した分数付き Study のバンドルは、修正版の制限付き Decimal context でバイト列を保ったまま読取りと同一要求の再利用ができた。

## 2. Package checkpoint chain

| Package | Status | Checkpoint SHA | Checkpoint report | Report-only SHA |
|---|---|---|---|---|
| P01 repair | COMPLETE (`PACKAGE_COMPLETE`) | `ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96` | [Checkpoint](packages/E11-G01_01_P01__checkpoint.md) · [Status](packages/E11-G01_01_P01__status.md) | `bf7f78acbd13c7f420726fcb600ff155b286362b` |
| P02 | COMPLETE (`PACKAGE_COMPLETE`) | `3a76a0aa1698037354b284ba7b5a875300473ce6` | [Checkpoint](packages/E11-G01_01_P02__checkpoint.md) · [Status](packages/E11-G01_01_P02__status.md) | `94758d3964eb92fb7df3619f7c5d31d8d996862e` |
| P03 | COMPLETE (`PACKAGE_COMPLETE`) | `858c9f73366036a2d1445e558135cd521f611462` | [Checkpoint](packages/E11-G01_01_P03__checkpoint.md) · [Status](packages/E11-G01_01_P03__status.md) | `94758d3964eb92fb7df3619f7c5d31d8d996862e` |
| P04 | COMPLETE (`PACKAGE_COMPLETE`) | `7dcf2061dae3c8832b2b3ec9be6900ad6ee7edb6` | [Checkpoint](packages/E11-G01_01_P04__checkpoint.md) · [Status](packages/E11-G01_01_P04__status.md) | `94758d3964eb92fb7df3619f7c5d31d8d996862e` |
| P05 | COMPLETE (`PACKAGE_COMPLETE`) | `72bcd6acaab6caf48827bf2bb6cd5e249afd658b` | [Checkpoint](packages/E11-G01_01_P05__checkpoint.md) · [Status](packages/E11-G01_01_P05__status.md) | `0fca54747758cf0e02e5a48d8227e6c8759981fe` |

記録273の限定例外に基づき、旧 P01 `9bff61f0eae25236f95f31f2cd3e7c81291f0167` → P02 → P03 → P04 → P05／旧候補 → 修正 P01 の各祖先関係を照合した。旧独立検証証拠 `2e56c2a04f4d11d10fdcb7b3ad5c148ab6747d91` と旧 Completion Report の証拠コミット `d0fc571c48d2dc3bf02e70ea4786d10db5394aa3` を履歴に保持した。 [Owner 記録273](../../../00_enhance_background/Revised_requirements_definition_documents/combined_review/273_20261125_g01_p01_003_s11_owner_authorization.md)

## 3. Candidate Assembly evidence

- Required package set complete: YES
- Dependency chain complete: YES（§2 の限定修正系譜）
- Unresolved package blocker: NONE
- Integration check: 実 ext4 の公開・Reader、Local CLI、FCI と契約検証
- Gate-wide regression: 274 passed / 0 failed / 2 deselected / 11 warnings
- Candidate-affecting uncommitted change: NONE
- Fixed Candidate fixation command / method: detached checkout の `git rev-parse HEAD`、実行対象の source/test/lock、旧候補からの差分、後続報告コミットの差分を照合
- Blocker / remaining work: NONE（Candidate Assembly）

開始時にブランチ `feature/ariadne_mvp_e11` の HEAD と FETCH_HEAD が開始 SHA に一致し、作業ツリーはクリーンだった。正本 G01 06 は一意で `WORK_PACKAGE`、必須 Package は P01〜P05。凍結状態は歴史的表示に対する記録268の判定規定と、正式09・記録272・273を照合して確定した。現行 S10 `4a355403c2a66a76a6e2965e16fdf7637258e33e` → 記録272 → S11 `af304408e6daa37d395e0dc6ca2ba0c173cadd65` の順で、両記録以外の凍結後契約差分はない。旧 G01_999 は BLOCKED で、Trial01 の正式08は存在しない。 [Owner 記録268](../../../00_enhance_background/Revised_requirements_definition_documents/combined_review/268_20261124_g01_trial01_assembly_freeze_authority_owner_decision.md) · [Owner 記録272](../../../00_enhance_background/Revised_requirements_definition_documents/combined_review/272_20261125_g01_p01_003_s10_owner_freeze.md) · [正式09](../../../10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-P01-003_Gate_Contract_Amendment.md)

## 4. Fixed Trial Candidate identity

```text
FIXED_TRIAL_CANDIDATE_SHA=ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96
```

全旧 Package、凍結契約、認可された数値修正と新規テストを含み、今回検証した実行状態を固定するコミットを選定した。

## 5. Changed files / candidate semantics

| 分類 | 旧候補からの差分 | 照合結果 |
|---|---|---|
| PRODUCT_SEMANTIC_CHANGE | `src/ariadne/shared/serialization/jcs.py` | `_number` の本体と Decimal import の削除だけ。AST 比較で他の公開関数・VERSION・規定外の差分がないことを確認 |
| TEST_IMPLEMENTATION_CHANGE | `tests/enhancement/enh_e11/g01/contract/test_jcs_context_independence.py` | 新規1ファイル。既存テストと固定ベクトルは同一 |
| DOCUMENTATION_ONLY | 中間の承認・契約・証拠記録 | 旧候補の系譜、記録271の受入改訂、正式09と S10/S11 が根拠。既存の独立証拠は旧候補に結び付く |

旧候補からの他の source・test・schema・runner・lock 差分はない。AST で追跡 Python 534件を調べ、JCS の直接16モジュール、間接のみ7モジュールを確認した。影響する Study/Config、Graph、FCI 出力、Privacy、Manifest/Factory、Publisher/Reader、Local CLI の該当テストをすべて再実行した。

## 6. Protected passed-Gate impact

| Passed Gate / protected surface | Preserved semantic | Coding-side regression evidence |
|---|---|---|
| 既存 Product / Scientific Core | v2 CLI 5件・Result v2・既存因果 operation stage/input matrix | §8 の必須回帰に含めて実測 |
| 既存依存境界 | ENH-E10 の `predictive-advanced` と因果 Runtime の import 制約 | baseline と置換候補で TOML の dependencies、optional-dependencies、dependency-groups が一致。修正で import を追加せず、動的 import や Provider 選択を追加していない |
| Product Frontend | ナビゲーションとアプリシェル | frontend tree `ab96281278c79c8626e66e72cb9116d24b9f3c1a` と対象テスト blob `390196f5c77d8dde7481b7169f9334962c6113be` が baseline・旧候補・置換候補で一致 |

## 7. Transition Debt impact

| TD ID | Action | Fact |
|---|---|---|
| `TD-G01-LEGACY-DEPENDENCY-GUARD-01` | preserve | OPEN。既存のプロジェクト全体検索と予測向け optional dependency の関係を別途扱う |
| `DEFERRED_PRODUCT_POLICY_BRIDGE` | preserve | UNFULFILLED / DEFERRED_TO_G10_P05。G10_999 の受入依存を維持。 [Owner 記録271](../../../00_enhance_background/Revised_requirements_definition_documents/combined_review/271_20261124_g01_acceptance_001_owner_freeze.md) |

## 8. Coding-side self-checks

検証は `_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate` の detached checkout、Linux WSL2、実 ext4、Python 3.12.16、pytest 9.0.3、causal-learn 0.1.4.8 で実行。ソート済み distribution の `Name==Version` 一覧の SHA-256 は `1fd46e30fdb9c3af93ba04eb8302f4b4a6c59f8e0c411a51d26b4dca908ba62a`。

| 証拠 | 確認値 |
|---|---|
| source tree | `4dbcfa3368ec79390cfa4a5fcdad58cd6864f231` |
| G01 test / fixture tree | `2d4677f2943f69aaa7d04b5663232794129190be` |
| Product / Scientific test tree | `650663a52557043f628d307ada99a16789b735fb` / `9d8064a5bd4ef4adabd728bceabb315e953d6a83` |
| `tests/conftest.py` blob | `43fd0a0f4cf7e5950d08268496c9f953e457bd67` |
| 凍結 JCS fixture SHA-256 | `ba1e4349d3bf2ff6a055eab1f802762164e3ef05ff4873c6cabfdf883dd9eaec` |
| `uv.lock` blob / 実ファイル SHA-256 | `2b83110e86b26b7969fbddf8f98a727370ae19f7` / `1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb` |

| 方法 | 終了コード | 実測結果 |
|---|---:|---|
| 下記 pytest コマンド | 0 | 274 passed、2 deselected、fork 警告11件、38.48秒 |
| 新規 regression の `test_numeric_bytes_digest_and_parse_do_not_depend_on_decimal_context[precision-6]` を旧候補ソースに対して実行 | 1 | 旧 `0.123457` と期待 `0.123456789` の不一致で1件失敗 |
| Python で seed 8785 の binary64 と境界近傍を生成し、既存 Node/V8 の `JSON.stringify` と比較 | 0 | 制限 context 下で106,105有限値に一致 |
| 旧 checkout の実 CLI で通常 context のバンドルを生成し、置換 checkout で `_read_and_check` と CLI を実行 | 0 | 制限 context 下で読取り・同一要求再利用が成功。変更要求を exit 5 / `RUN_ID_CONFLICT` で拒否。丸めを挿入した旧バンドルを `ARTIFACT_HASH_MISMATCH` で拒否し、検証前後の5ファイルのバイト列を照合 |
| 既存依存ガードを pre-P01 baseline と置換 checkout で個別に pytest 実行 | 1 / 1 | 両方で L87 の `assert dependency not in project_config` が `lightgbm>=4.7.0,<4.8` を検出 |
| Git 差分・祖先、AST、改修2ファイルの `compile` | 0 | 承認差分と保護対象を照合 |

```sh
repo=$(pwd)
cd _tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate
export PYTHONPATH="$PWD/src:$PWD"
"$repo/.venv/bin/python" -m pytest -q -ra tests/enhancement/enh_e11/g01 tests/scientific tests/product/test_cli_contract.py tests/product/test_enh_e4_g07_p03_cli_boundary.py tests/product/test_enh_e4_g04_result_artifact_contract.py tests/product/test_domain_and_snapshot.py tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py tests/product/test_enh_e5_g03_p02_identification_estimation_separation.py tests/product/test_enh_e3_causal_workflow_regression.py tests/product/test_estimator_compatibility_e1a.py --deselect=tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_no_prohibited_causal_runtime_dependency_is_declared --deselect=tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py::test_navigation_route_change_has_no_execution_revision_metadata
```

| 選定対象 | Lifecycle / Layer | 07項目 / DD・観測 |
|---|---|---|
| G01 `contract/test_{local_codec,graph_evidence,jcs_context_independence}.py` | enhancement / contract | 07-01/03/04、SPEC・GRAPH・MAN。RFC 8785 境界・tie、凍結7正例・7負例、Decimal flags/traps、bytes/digest/parse |
| G01 `integration/test_{local_publication,local_cli}.py` | enhancement / integration | 07-02/05/06/07/11、REF・PUB・READ・RUN・PRIV。実 FS の競合・故障・cross-context readback、Privacy、同一要求と変更要求 |
| G01 `integration/test_fci_discovery.py` | enhancement / integration | 07-08/10、CAP・METH-P106。選定 FCI の実 API、Graph 出力、適格性と非 null BK 拒否 |
| `tests/scientific` と選定した `tests/product` | 既存 suite / 各既存層 | 07-12、RUN06・PUB10・MAN06・READ06・EFF05。旧 CLI・Result v2・stage/input matrix を含む保護回帰 |

旧バンドルの Study/request SHA-256 は `0eafa62cb63af7fa6cbe6c8fc82f5a8ce0aa0c9090344d0889ac264fc80cba76`、Graph semantic は `be7144ca96823095b33f515dacf8902a13ff869bb6c70ff551631a29e906a1b5`、Manifest の物理 SHA は `0d9806b48c81eeefe839c2f5b44f150030f6c78ea16f2ae77f62170fb22429e4`、Marker は `d6322bebba881bdd23105587aaa26b68fc623a9d4aa046fb0e54a35f8c23a2c1`。現行の通常・精度6生成バンドルの相互読取り、同一要求の SHA と cross-file 照合は pytest で検証した。

選定外は記録269で明示された2 node ID のみ。依存ガードは baseline と置換候補で同じ FAIL を再現し、`PRE_EXISTING_FAILURE` とした。元のガードが先行 assertion で実行できなかった `lightgbm`、`dowhy`、`econml` の直接 import 制約も個別に照合した。ナビゲーションはテストの直接入力と frontend 全体が不変のため `OUT_OF_SCOPE_FOR_G01` とした。以前の `FileNotFoundError` と旧 Assembly の268件通過・2件失敗の実測は履歴として保持する。 [Owner 記録269](../../../00_enhance_background/Revised_requirements_definition_documents/combined_review/269_20261124_g01_trial01_assembly_regression_baseline_scope_owner_decision.md)

## 9. Post-candidate changes

- Changes after Fixed Candidate: DOCUMENTATION_ONLY
- Diff description: P01 状態報告とチェックポイント報告、および本 Completion Report
- Candidate semantics unchanged: YES

## 10. Handoff to Test / Audit Agent

- Fixed Trial Candidate SHA: `ae40ab9e7a942a4aa97d7cde3c8ea34ba3686c96`
- Completion report: this file
- Expected next action: 置換候補で Item 001 の identity audit を行い、現行 07/09 と影響閉包に基づいて Items 002–013 および独立 S09 を再評価する。
- B05、T3 および G01_999 は独立工程。T3 正式実行は未認可。旧独立検証結果は旧候補の証拠として参照する。 [G01 07](../../../10_enhance_instruction/G01/07_Ariadne_ENH-E11_G01_test_instruction.md)

## 11. Facts / Interpretation

### Facts

承認下の修正を含む2ファイル差分と全 Package の祖先関係を確認した。置換 checkout 上で必須回帰274件が通過し、旧バンドルの読取り・再利用と不整合の拒否を再現した。

### Interpretation

置換候補は G01 / Trial 01 の独立検証へ引き渡せる。既存の依存ガードは OPEN のまま追跡する。

## 12. Evidence commit identity

本報告を記録したコミットの `EVIDENCE_COMMIT_SHA` は terminal handoff に記録する。
