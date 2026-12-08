# ENH-E11 Enhance構想承認記録

> Document class: Planning / Decision Artifact
> Status: HISTORICAL_DECISIONS_CAPTURED / NEW_G01_C_POLICY_ADOPTED / EFFECTIVE_SNAPSHOT_PENDING
> 旧判断と下記の新Runに対する実際のOwner判断を区別して記録する。過去の実際のOwner判断を再構成用の意味入力として整理する。

- Decision: 旧DEC09構想・Scope・要件意味・Architecture方針採用済み。後発の明示変更を優先。
- Decision timestamp: 2026-11-16 JSTおよび下記の個別日付（旧Run）。
- Decision authority: Human Owner（過去記録に基づく）
- Reviewed proposal: 旧01/02、後発記録。新01 draftは新Runで未確定。

## Approved scope
Phase 1〜3、68 Scope/41 Method/10 UC、社内Scientific Core・Local CLI・durable file。外部Backend optional、FCI/PAG不確定性、Frontdoor数値推定、明示的Negative Control、B0/B1/DRIV等のEstimand区別とAR集合。新Web UI/API/Worker/DBとPhase 4を除外する。

## Conditions / constraints
| Historical decision | Retain effective meaning |
|---|---|
| DEC09 (11/16) | 採用Scope・要件意味・Architecture基本方針。過去実行認可ではない。 |
| 129 (11/21) | Row intermediateはexecutor self-opt-in。独立承認者・Ed25519署名等は撤回。後発137の単一Study opt-inを優先。 |
| 131 (11/21) | 過剰ACL/xattr/mount proof、必須JS実行、ENV-COMBINED必須、顧客納入機構を縮小。実安全・JCS期待値・Scienceは保持。 |
| 134 (11/22) | NFR-034 MUST/DEFERRED/UNVERIFIED/FUTURE、現ENH実装/受入の条件ではない。 |
| 137 (11/22) | S02-01単一Study opt-in、02 policy_ref除去、03 Method schema factoring、04 upstream science evidence再利用はclosure立証条件、05共通bounded Parquet、06 Local Graph content hash/provenance、07 invariant-oriented FS matrix、08 evidence-based regression/過剰Port削減。 |
| 167 (11/22) | P3-M04 DID_2X2 ATTのみ、STAGGERED構文認識しても実行不可、将来DEFERRED。 |
| 156/177 | 独立科学意味・実環境証拠を維持。旧review/approvalの工程名や例外的実行認可はissue26-v1へ転用しない。 |
| AMD ACCEPTANCE-001 | BridgeはG10へ延期、BK-positive・真正の科学的negative生成は旧延期Scopeとして照合。 |
| AMD T3-001 (12/06) | Owner C policy adopted、9×500、EP≥.80、F≤.15、IUT・R/A報告のみ。正式受入契約化未完、新Runで独立検討。 |

## DEC-E11-V2-G01-01 — 新Run C policy adoption

- Decision timestamp: 2026-12-08 23:06 JST (Owner chat message 2026-12-08T14:06:06Z).
- Owner original: 「C案を採用するが、その前に一点確認したい。」
- Follow-up instruction: 「継続して工程を進めよ」 (2026-12-09 00:38 JST). Directory separation confirmed against Git tree; no outstanding directory objection reported.
- Target: ENH-E11-20261208-v2 / G01; planning proposal at b218790c08ba576fb8b9b808335a5e4869c570dc.
- Adopted: 9 cells × 500, EP≥.80, F≤.15, 18 hard comparisons IUT one-sided .05 (Wilson + exact tail), R/A report only, fresh non-overlapping stream, old attempts excluded, INCONCLUSIVE without a FAIL maps to BLOCKED, no automatic additional attempts. Exact contract/independent scientific verification maintained.
- Scope: scientific acceptance policy only. No approval of exact freeze SHA, execution grant, registration, candidate, or PASS. Prior results exposure remains unknown; report campaign-specific inference only and disclose old campaign; independent review prior to formal execution.

## Explicit non-approval
新Runの確定上位契約、Gate再分解、06/07 freeze、Coding Authorization、科学計算実行、Gate acceptance、正本昇格は未成立。旧承認・旧独立判定は履歴のみ。新C方針採用は承認済みだが、具体的な凍結対象・実行承認とは区別する。

## Required follow-up
旧採用判断と最新RD/LDD/BD/IF、17 AMDの具体意味を照合し、新実効snapshotを作成。過去判断に含まれた内部設計の粒度はCoding Agent委譲に合わせて整理。矛盾・重要な意味変更があればOwnerへ具体的に提示。旧T3部分試行結果のexposureは未確認と明記し、全campaignを通じた誤受入率を主張しない。正式登録前に独立Reviewerが推論scopeを確認する。

## Provenance
[旧02](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/02_enhancement_concept_approval_record.md)
[129](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/129_20261121_dec_g05_local_row_export_simplification.md)
[131](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/131_20261121_dec_prep04_design_proportionality_owner_simplification.md)
[134](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/134_20261122_dec_nfr034_deferred_correction.md)
[137](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/137_20261122_dec_s02_eight_simplifications_owner_approval.md)
[156](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/156_20261122_dec_s05_02_03_owner_review_and_environment.md)
[167](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/167_20261122_dec_s09_p3m04_owner_a_propagation_audit.md)
[177](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/00_enhance_background/Revised_requirements_definition_documents/combined_review/177_20261123_dec_g01_exec01_owner_adopted_evidence_rephasing.md)
[AMD ACCEPTANCE](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-ACCEPTANCE-001_Gate_Contract_Amendment.md)
[AMD T3](https://github.com/kousuke-ota-datascience/causal-atelier/blob/b19f685d8f464a06dadbc2afd976c108b491bc38/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/10_enhance_instruction/G01/09_ENH-E11_G01_AMD-E11-G01-T3-001_Gate_Contract_Amendment.md)
