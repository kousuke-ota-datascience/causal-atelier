# ENH-E11 G01 / P05 / Trial 01 再実行停止報告

| 項目 | 記録 |
| --- | --- |
| 実行結果 | `BLOCKED_CONTRACT_AMBIGUITY` |
| 実行ブランチ | `feature/ariadne_mvp_e11` |
| `START_SHA` | `b64bb385cca120dd7af6154ea3cb87ae3b2b0ac3` |
| S10 凍結 SHA | `d5b7fab759b27ed8427a46256bac5ac8231e0c77` |
| S11 承認 | `DEC-G01-P05-001-S11-REAUTH-02` |
| S11 記録コミット | `b64bb385cca120dd7af6154ea3cb87ae3b2b0ac3` |
| 契約変更 | `AMD-E11-G01-P05-001` |
| P05 チェックポイント | なし |

## 実行前確認

- `causal-atelier/feature/ariadne_mvp_e11` と fast-forward で同期し、作業ツリーがクリーンであることを確認した。S10 は HEAD の祖先であり、凍結後の差分は承認記録 251・252 のみだった。 [限定 S11 承認記録 252](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/252_20261124_g01_p05_001_limited_s11_owner_reauthorization_02.md)
- 凍結時・HEAD・作業ツリーの `uv.lock` の Git blob は `2b83110e86b26b7969fbddf8f98a727370ae19f7` で一致した。実ファイルの SHA-256 は `1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb`。
- 既存の P01〜P04 チェックポイントが HEAD の祖先であることと、各 Package の完了・検証記録を確認した。Trial 01 の既存 P05 チェックポイントや 08 remediation は見つからなかった。

| Package | チェックポイント |
| --- | --- |
| P01 | `9bff61f0eae25236f95f31f2cd3e7c81291f0167` |
| P02 | `3a76a0aa1698037354b284ba7b5a875300473ce6` |
| P03 | `858c9f73366036a2d1445e558135cd521f611462` |
| P04 | `7dcf2061dae3c8832b2b3ec9be6900ad6ee7edb6` |

## 停止理由

AMD-001 は、前回の Manifest 生成の境界を Application 所有の `LocalManifestFactoryPort` と CLI Adapter により明確化した。改訂後も、P05 §6.4 は `begin` 後に Manifest Factory などが失敗した場合、公開前に当該 run の staging を中止するよう求めている。 [P05 契約](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/06_G01_P05_cli_use_case_privacy.md) · [前回の停止報告](014_G01_P05_manifest_factory_boundary_blocking_report.md)

既存の `LocalPublicationPort` は `begin`、`seal`、`publish` を、返却される `StagingArtifactSink` は `stage_bytes` を提供する。どちらにも中止操作がない。`abort` は P02 の具体 Publisher に存在するが、P05 の UseCase に注入される契約からは呼び出せない。公開前の失敗時にどの境界が当該 staging を明示的に中止するか確定できず、保護された P02 のインターフェースを変更する承認もないため、実装前に停止した。 [公開 Port](../../src/ariadne/capabilities/causal/ports/local_io.py) · [StagingArtifactSink](../../src/ariadne/scientific/ports/artifacts.py)

## 実測結果

実 ext4 上の private 一時ディレクトリで、既存 Publisher の `begin` を呼んだ。公開 Adapter と返却 Sink に `abort` がないこと、staging ディレクトリが作られたこと、Marker と最終 run が存在しないことを確認した。この試験では P05 Manifest Factory の失敗処理そのものは実行していない。

```sh
.venv/bin/python -m pytest -q tests/enhancement/enh_e11/g01 tests/product/test_cli_contract.py tests/product/test_enh_e4_g07_p03_cli_boundary.py tests/product/test_enh_e4_g04_result_artifact_contract.py tests/product/test_domain_and_snapshot.py
```

既存の focused tests と Product 回帰は **207 件通過**。既存の fork に関する非推奨警告が 11 件出た。

## 再開条件と実施状況

正式変更管理で、公開前の失敗時に staging を中止する責務と呼び出し契約、対象 run の照合、公開済みまたは公開状態が不確定な run に対する扱い、および保護された P02 への変更が必要な場合の許可範囲を確定する。凍結契約を改訂する場合は、正式 09 承認、S10 再凍結、別個の S11 再承認を経て実行前確認をやり直す。

停止時点で変更ファイルはなかった。P05 の実装、新規 focused verification、公式 Package レポート、チェックポイント、コミット、push は未実施。
