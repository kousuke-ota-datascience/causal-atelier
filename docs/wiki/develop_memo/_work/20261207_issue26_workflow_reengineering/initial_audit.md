# Issue #26 Workflow reengineering — initial audit and disposition

## 1. Scope and status

作業開始baseline `82ea702021ce453a4e3f32bf4c5a8a6f36621daa`、archive evidence `b19f685d8f464a06dadbc2afd976c108b491bc38`。本作業は製品開発から独立する。正式Enhancement IDは未指定のためIssue番号を作業IDとする。共通template（以下T）= `docs/wiki/develop_memo/_work/agentic_enhancement_workflow_template/`。旧E11 instance（E）= `docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/`。TのREADME / Appendix / 06 / 07 / 04 / 30 / 10/20/30/50 prompt / readiness validator と Eの40 README・変数規約・旧G01 Completion/999/T3停止記録を確認。全71 manifest対象、Notion PSD本文、validator全ロジック、全06/07/Pxx、実Linux環境は未監査。下表の採否は改訂設計候補であり、正式適用版の承認・実装済みを意味しない。

## 2. WF-01〜15 disposition

| ID | 観測根拠と現行規定 | 改訂の採否・理由 / 次の検証 |
| --- | --- | --- |
| WF-01 | T Appendix §1.4.1–3 は06/07 statusをauthorityとしつつ実質blockerを条件化。E Completion §3はOwner268/272/273で歴史的表示を例外解決。 | 採用：発行時表示を非権威化し、明示的有効承認で解決。旧DRAFT＋有効承認、未承認、矛盾を対照。 |
| WF-02 | T README §2.1、Appendix §1.4.8、06/07のCONTROL_SHEET_PATH、EのS10/S11個別記録。 | 採用：内容06/07、許可Owner記録、候補Completion、判定999を分離。新状態台帳は必要性未証明のため不採用、正規承認記録の形式・位置を次工程確定。 |
| WF-03 | E Completion §4–5はCandidateと証拠commitを区別、E40はfull SHA照合。 | 採用：完全SHAは維持し、承認対象path/blobの閉包比較。管理記録のみと実質差分を対照。 |
| WF-04 | E 09・S10/S11・Owner272/273による置換候補、Tの08/09経路。 | 採用：依存単位に限定した失効。差分不明は停止、科学変更や公開契約変更はOwner審議。 |
| WF-05 | T 00変数・10/20/30/50 prompt、E40 README。最小ID起動は既に存在、承認解決が不足。 | 維持＋改訂：固定変数の実体化・最小runtime ID、統一解決手順。新ID必須化は同一enhancement内再実行の識別に必要な範囲のみ。 |
| WF-06 | T WP coding promptはassigned Pxxのみをauthorityとしscope外で停止。E 09の多数amendment。 | 採用：局所原因・影響・委譲条件を確認して内部修正、上位変更や不明をEscalation。 |
| WF-07 | E 999 §Protected regressionにbaseline再現LightGBM FAIL、Navigation影響外、274 pass。 | 維持＋改訂：影響閉包・共通重要機能・baseline比較、4分類と科学FAILの分離を07/999へ。 |
| WF-08 | T README Step4、04設計、30詳細設計、06/Pxx freeze順序。 | 採用：上位契約・既存互換性・独立受入を事前検証。内部詳細設計はfreeze対象から外す。ただし詳細設計に記載された公開契約等を移管して維持。 |
| WF-09 | E archive combined_reviewは多数の番号付き記録、TのREADMEはauthorityと索引を区別。 | 採用：既存pathを保つファイル名由来の索引。実装初回として[保管版索引](combined_review_index.md)を生成。Tのsnapshot作成ガイドへ索引の作成・更新・非authority規則を先行反映。 |
| WF-10 | T 04と30設計はPlanning/Decision artifact、Pxxは独立契約。 | 採用：A原則/B既存設計利用の共通フロー、実装後30更新、独立期待値へのアクセス分離。 |
| WF-11 | E T3 transitionでWSL shutdownとSIGTERM、独立runner既存。 | 採用：runnerをagentセッションから分離、既存実装から再利用調査。正常・異常・切断・再開を実環境で試験。 |
| WF-12 | Issue記載Warm/Cold外挿は比較条件が異なる。E T3のFは技術失敗を含む。 | 条件付き延期：Cold固有保証を維持。paired同等性・状態汚染・失敗分母と統合規則が独立承認されるまでWarm正式採用しない。 |
| WF-13 | E T3-001のv1事前確認と外挿、停止実績。 | 採用：正式経路のCPU/wall/RSS・監視費用・ばらつきを実測、事前予算・停止・復旧規則を固定。 |
| WF-14 | T 07 §7.1、Browser E2E policy、E T2/T3。 | 維持＋改訂：保証主張と証拠対応を先に設計、全層一律要求を避ける。独立科学FAILは停止。 |
| WF-15 | Issueの費用比較、E T3既存single worker。正式比較実測未確認。 | 延期：batch/常駐/並列の実測・再現性・状態汚染と費用対効果を検証後に採否。現段階で汎用runner新設しない。 |

## 3. 改訂実装順序と出口

1. Archive参照・初期監査・設計境界を確立（本commit）。
2. 全T/対象E/PSD・現行Control Planeとvalidatorの精査。重複状態・参照グラフ・変更影響を特定。必要な承認記録の正規schema、失効規則とrole viewを確定。実装案の過剰設計を除去。
3. TのREADME/Appendix/00/06/07/Pxx/08/09/20/30/40全関連promptとvalidatorを一貫改訂し、manifestを再生成。既存の独立性・Gate/Trial/Package・999判定・命名・test lifecycle・必要なBrowser E2Eを保護。
4. 正常/異常対照ケース、prompt instance生成、実行ready判定、runner実環境と復旧を独立検証。WF-12/15は採否保留の条件を記録し、不必要な実測・正式科学試行は実施しない。
5. 版確定、旧G01を誤起動しない新G01 handoff。要件・基本設計は再利用候補。Issue #26は全受入条件を満たすまでOPEN。

次工程の具体的な設計入力は [workflow design candidate](workflow_design_candidate.md)。初回commitはアーカイブ・参照性および改訂作業のベースを実装。続くWF-09 commitでsnapshot作成ガイドと該当manifest entryを更新。他の実行・契約規約は未変更。
