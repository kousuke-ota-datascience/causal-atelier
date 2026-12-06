# ENH-E11 G01 / Trial 01 Candidate Assembly 停止報告

| 項目 | 実行結果 |
| --- | --- |
| Gate / Trial | `G01` / `01` |
| 状態 | `BLOCKED_INTEGRATION_VERIFICATION` |
| ブランチ | `feature/ariadne_mvp_e11` |
| 同期後の HEAD / FETCH_HEAD | `b05be3106341de38ecfe70a3dd58269768078c50` |
| 作業ツリー | クリーン |
| Fixed Trial Candidate / READY_FOR_TEST | 未確定 |
| 公式 Completion Report / 証拠コミット / push | 未作成 / 未作成 / 未実施 |

## Owner 承認と Package 照合

`git pull --ff-only causal-atelier feature/ariadne_mvp_e11` は同期済みと報告した。前回停止時の HEAD `0fca54747758cf0e02e5a48d8227e6c8759981fe` 以降は、承認記録268の追加のみだった。決定 `DEC-G01-ASSEMBLY-FREEZE-AUTHORITY-01` を適用し、記録266が指定する S10 `307404e01c43bb83a286986f8f6d124e53032509` と記録267の S11 `7c15920ab46c46b3a084432736c2c32fbb087e92` の祖先関係を確認した。S10 と S11 の間の差分は管理記録266・267のみで、S10 から同期後の HEAD までに Gate 契約・公開 Schema 文書の差分はなかった。正本 Gate 06 の `WORK_PACKAGE` と必須 Package P01〜P05 を確認し、前回の凍結状態に関する停止を解消した。

| Package | 正本状態 | チェックポイント |
| --- | --- | --- |
| P01 | `PACKAGE_COMPLETE` | `9bff61f0eae25236f95f31f2cd3e7c81291f0167` |
| P02 | `PACKAGE_COMPLETE` | `3a76a0aa1698037354b284ba7b5a875300473ce6` |
| P03 | `PACKAGE_COMPLETE` | `858c9f73366036a2d1445e558135cd521f611462` |
| P04 | `PACKAGE_COMPLETE` | `7dcf2061dae3c8832b2b3ec9be6900ad6ee7edb6` |
| P05 | `PACKAGE_COMPLETE` | `72bcd6acaab6caf48827bf2bb6cd5e249afd658b` |

チェックポイントは表の順に後続コミットの祖先だった。P05 チェックポイント以降は報告書4件と承認記録268のみで、検証対象は P05 チェックポイントと同じソース・テストだった。`uv.lock` の Git blob `2b83110e86b26b7969fbddf8f98a727370ae19f7` は S10、P05、HEAD で一致し、実ファイルの SHA-256 `1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb` は S10 の内容と一致した。

AMD-001〜004の限定差分を確認した。静的検証では P02 の Publisher と Adapter の対象外メソッドに AST 差分がなく、既存 Product テストは対象関数の外側でテキストが一致した。`pyproject.toml` の意味上の差分は Local CLI 登録1件だった。CLI 登録の追加・欠落・改名・接頭辞内と外への登録先変更の5つの負例を拒否し、変更された Python ソース30件をコンパイルできた。

## 実測結果

実行環境は Linux WSL2、実効 UID 1000、作業領域 ext4、Python 3.12.16、pytest 9.0.3、causal-learn 0.1.4.8。G01 テストツリーの Git object ID は `4c1911603eb58e52363fa141ea252c567273c1f2`。

| 実行 | 終了コード | 結果 |
| --- | ---: | --- |
| G01 integration/contract と P05 で使用した Product 回帰 | 0 | 226件通過、fork 警告11件 |
| 上記に現行 Scientific Core と関連 Product 回帰を追加 | 1 | 268件通過、2件失敗、fork 警告11件 |
| P01前のファイルを一時ディレクトリに展開し、依存宣言の失敗テストを再実行 | 1 | 同じ `lightgbm` assertion で1件失敗 |

```sh
.venv/bin/python -m pytest -q -ra tests/enhancement/enh_e11/g01 tests/product/test_cli_contract.py tests/product/test_enh_e4_g07_p03_cli_boundary.py tests/product/test_enh_e4_g04_result_artifact_contract.py tests/product/test_domain_and_snapshot.py
.venv/bin/python -m pytest -q -ra tests/enhancement/enh_e11/g01 tests/product/test_cli_contract.py tests/product/test_enh_e4_g07_p03_cli_boundary.py tests/product/test_enh_e4_g04_result_artifact_contract.py tests/product/test_domain_and_snapshot.py tests/scientific tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py tests/product/test_enh_e5_g03_p02_identification_estimation_separation.py tests/product/test_enh_e3_causal_workflow_regression.py tests/product/test_estimator_compatibility_e1a.py
```

## 未充足条件と再開

1. `test_no_prohibited_causal_runtime_dependency_is_declared` はプロジェクト全体の TOML から `lightgbm` を検索するため、既存の `predictive-advanced` オプション依存を検出して失敗した。依存宣言を追加したコミットは ENH-E10 の `488ba81d5d8d6177f0f0ac80b9dc43364fc32a06`。P01直前の `ff38f2248ed5b6355a0c61ce9a3f575b6db21305` も同じ結果だった。既存回帰の契約上の扱いに関する正式判断、または承認済みの修正が必要。 [依存宣言テスト](../../tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py#L79)
2. `test_navigation_route_change_has_no_execution_revision_metadata` は `node` を起動できず `FileNotFoundError` で停止した。利用可能な Node.js を PATH に置いた環境で再実行するまで、判定対象のナビゲーション動作は未確認。 [ナビゲーション回帰テスト](../../tests/product/test_enh_e5_g03_p03_causal_runtime_regression.py#L53)

両条件を解消した後に関連回帰を再実行し、Assembly 条件の成立を確認する。独立 S09、B02/B04、B05、実 FS/Reader、T2/T3、独立07と G01_999 の受入義務は引き続き有効で、`DEFERRED_PRODUCT_POLICY_BRIDGE` は未完了。
