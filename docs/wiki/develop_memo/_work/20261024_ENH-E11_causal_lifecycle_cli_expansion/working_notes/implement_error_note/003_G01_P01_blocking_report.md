# ENH-E11 G01 / P01 / Trial 01 再実行停止報告

| 項目 | 記録 |
| --- | --- |
| プロジェクト | Ariadne |
| 実行結果 | `BLOCKED_CONTRACT_AMBIGUITY` |
| 実行ブランチ | `feature/ariadne_mvp_e11` |
| `START_SHA` | `f33a6a614881f69cc8db4216ce295072ff87b58c` |
| 改訂後の暫定 S10 凍結 SHA | `707f6aaac1df5393dbf762448c41db2f1c9dbf35` |
| `PACKAGE_CHECKPOINT_SHA` | なし |

## 実行前確認

- 指定ブランチを fast-forward で同期し、実行開始時点の作業ツリーがクリーンであることを確認した。
- Owner 承認記録 185（正式な 09 契約変更）、186（暫定 G01-S10 再凍結）、187（限定 G01-S11 再承認）を確認し、最新ハンドオフ 188 に従って改訂後の凍結 SHA を実行基準とした。 [最新ハンドオフ](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/188_20261123_g01_p01_trial01_coding_restart_handoff.md)
- 改訂後の凍結 SHA から開始時 HEAD までの差分は承認・運用記録だった。凍結時と作業ツリーの `uv.lock` の Git blob は `2b83110e86b26b7969fbddf8f98a727370ae19f7` で一致した。ファイルの SHA-256 は `1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb`。
- 通常の Trial 01 を切り替える正式な Gate FAIL・remediation 記録は見つからなかった。

## 停止理由

改訂済み P01 §6.5.1 は `graph_negative_reason_codes` を `tuple[str, ...]` と定義している。§6.5.3 は、科学的な Graph-negative 候補について、タプルが空でなく、全コードが `status_payload.reason_codes` に含まれることを要求している。同じ節は、Backend・スキーマ・I/O などの技術的失敗を科学的な Graph-negative として扱うことを禁じている。 [P01 契約](../../docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/06_G01_P01_local_contract_codec.md)

例えば、他の候補条件を満たした入力で、技術的失敗を表す同じ文字列をタプルと Status の両方に入れると、明示された照合条件を満たす。P01 契約には、ファクトリが科学的な理由と技術的失敗を区別するためのコード集合や型付きの判別条件がなく、受理・拒否の境界を一意に決定できなかった。この例は契約上の検討であり、実装やテストの実測結果はない。

## 再開条件と実施状況

P01 が受理できる科学的理由コードの集合、またはファクトリで検証可能な型付きの判別条件を、P01 契約に明示する。凍結契約を変更する場合は、正式な変更・影響評価と改訂後の承認を経て、実行前確認をやり直す。

実装前に停止した。停止時点で変更・未コミットファイルはなかった。focused verification、チェックポイント、公式 Package status report、コミット、push は未実施。本ファイルは停止後に依頼された作業報告。
