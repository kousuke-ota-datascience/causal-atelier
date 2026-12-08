# Agentic Enhancement Workflow — issue26-v1

**Released version: issue26-v1 (2026-12-08 JST).** Issue #26の独立審査、Owner承認済みの受入範囲の明確化、局所修正とセルフチェックに基づく共通authoring/runtime source。新規Enhancementの計画・instance生成に使用できる。各Gateの実行は固有の契約・承認・独立検証を別途確立する。既存Enhancementと旧Gate/Trialは過去の契約・証拠を維持し、暗黙の移行を行わない。

## 1. Purpose and semantics

科学的・技術的品質、独立性、再現性、公開契約を維持し、不要な承認・SHA照合・Agent工数を減らす。Gateはdownstreamが依存可能となるsemantic acceptance boundary。実装量だけを理由にGateを増やさず、Work Packageをbounded execution unitとして分割する。TrialはCandidate作成と独立判定のtransaction。Agent interruptionや通常の局所修正で新Trialを作らない。Gate PASSは独立999だけが成立させる。

| Domain | Canonical authority |
|---|---|
| 要求・上位設計 | approved effective requirement/design snapshot |
| 実装 | Gate 06 / assigned Pxx / current consolidated 08 |
| 独立受入 | 07 + protected independent assets |
| 承認・認可 | Gate-local 05_gate_authority.json |
| Package complete | canonical package status report + checkpoint |
| Fixed Candidate | canonical Implementation Completion Report |
| Gate decision | independent 999 |
| Contract amendment history | 09 / append-only 80 |
| Audit / review / stock design | 00・30詳細設計・20 detail等、それぞれの責務 |

05は実効権限を一意に参照する記録であり、全体進捗やGate判定を複製するmutable state sheetではない。P00とlocal READMEは任意のauthoring/index資料。レビュー索引は既存pathを保持し、根拠を原文へリンクする。SHAは完全commit identityを保持し、固定契約・実装Candidate・管理/evidence commitを区別する。

各文書は自身の責務に必要な目的、前提、入力、実行内容、判断基準、出力を自己完結的に記載する。外部正本は具体的な対象と取得情報を示す。normative meaningを不明な参照へ委譲しない。実行指示は肯定形と明示停止条件で記述する。ASCII technical English filename、nested READMEはpath-derived postfix（[naming convention](README_NAMING_CONVENTION.md)）。

## 2. Authoring sequence

1. Issue/problem/goal、scope、重要制約と要求を00の01–03へ記載し、Ownerの必要な決定を02等に記録する。Architecture責務/依存方向、runtime entrypoint、persistence/schema/migration等に重要変更がある場合はconditional architecture reviewを実施する。
2. 承認された要件・基本設計・公開契約のeffective snapshotを整合させる。canonical product文書への昇格は既存の独立受入・promotion条件に従う。04 design delta、05 traceability/compatibility reviewへ対応を記録する。
3. Gateをsemantic claimから分解する。06/07 draftを作成し、SINGLE_EXECUTIONまたはWORK_PACKAGE、Gate dependency、required packagesを決める。WORK_PACKAGEでは全Pxxをmaterializeし、dependency DAG、entry/exit、focused checks、保護制約を自己完結的に記載する。P00は必要なら作る。
4. 科学的意味・機能要求・公開API/Schema・重要Architecture・Privacy/互換性・独立受入を保護する。内部詳細設計はCoding Agentへ委譲する。06/Pxxに対象Component、適用可能なDD input path、更新可能なDD output path、委譲scopeを具体化する。適用可能な設計がなければAで作成、あればBで利用・改訂し、実装完了時にstock DDを同期する。設計に混在する上位契約は事前に保護対象へ明示する。
5. 07はAC、独立期待値、Oracle、負例、必要test layer、environment、regression、decision ruleを具体化する。Coding self-checkを独立証拠にしない。事前に判定可能な契約矛盾・互換性・科学的受入設計をreviewし、実装依存の実測は07/999の必須義務として維持する。未実施をPASSとしない。
6. 06/07/PxxのProtected inputs、06 Candidate paths、Pxx Checkpoint paths、07 Guarantee pathsにtransitive closureを指定する。必要なsource、schema、dependency、test/Oracle、config等の包含をreviewする。未解決mandatory contract/権限があればauthoringを継続する。
7. Ownerがexact target commitと許可scopeを承認する。Freezeとexecution grantは異なる意味で、一つのOwner決定に明示してもよい。[Gate authority record](10_enhance_instruction/GATE_AUTHORITY_RECORD.md)に従って05を生成し、commit/pushする。05の空例はgrantではない。旧FROZEN/DRAFT文字列は承認としない。管理記録更新で再承認しない。
8. [Operator appendix](README_Appendix_HowToUse.md)の手順でversioned instanceと各roleのreadinessを確認する。

## 3. Design delegation and blocking

Coding Agentはassigned contractを唯一の実装規範として、A/Bを同一工程で選ぶ。内部Class、private interface、局所refactoring等は上位契約と互換性を満たす範囲で決定する。重要設計・科学/製品選択・権限外・影響不明なら停止しOwnerへ選択肢と根拠を示す。局所blockingは関連契約・code・再現から必要範囲だけ調査して解消する。全面的な再reviewや無関係なcleanupを繰り返さない。独立Oracle/期待値/thresholdはCoding Agentの変更権限外。実装完了時に詳細設計と実装を同期し、判断・検証は20 reportへ記録する。

## 4. Runtime routing and identity

| Route | Entry | Completion |
|---|---|---|
| SINGLE_EXECUTION | 10 single | Completion READY_FOR_TEST |
| WORK_PACKAGE | 10 package per assigned Pxx | State PACKAGE_COMPLETE + checkpoint |
| Assembly | 20 after all required Package evidence | Fixed Candidate / Completion |
| Independent verification | 30 | canonical 999 |
| test-side BLOCKED | conditional 31 | same Trial repair evidence, return 30 |
| formal FAIL | current 08, 40 | new Candidate for next authorized Trial |
| orchestration | 50 | read-only role dispatch |

All roles use the same instance readiness CLI. Runtime identities are Gate, Trial, Package when required, plus instance prompt; Run/version/repo/branch are fixed at materialization. Role-specific permissions are derived from approved 05; no arbitrary old record fallback. Candidate is fixed by Completion, independent execution uses clean detached exact Candidate. Approval/evidence-only HEAD changes do not replace Candidate or invalidate unchanged protected sets. Scope is checked before push; every changed execution commit must fit the explicit grant. Operator must enforce trusted approval provenance and role segregation; Git does not authenticate Owner by itself. This internal trusted-operator workflow uses procedural separation of assigned normative inputs and verified write scope, not filesystem read ACLs or separate Git credentials. Coding must not use or change independent expectations/Oracle; protect these assets in 05, review any independent-contract change separately, and keep the independent verdict separate from Coding evidence.

## 5. Change and acceptance

- Management evidence only: retain unchanged grant and Candidate.
- Delegated design/code in scope before Candidate: focused checks and checkpoint, no unnecessary Owner reapproval.
- Changed protected contract: assess affected closure; Owner-approved 09 + 80 history and re-baseline where required; affected grant/evidence only.
- Actual Candidate change after fixation: explicit revised execution identity and new Candidate; evaluate affected evidence independently; preserve old history.
- Independent AC/Oracle change: independent review and Owner approval, never fit to candidate failure.
- Unknown scope/identity/effect: stop affected execution.

PASS establishes downstream reliance only if current effective upstream Trial/999, historical valid grant and protected/guarantee surfaces remain valid. Routine grant closure does not revoke acceptance. No 999 PASS from Package/Assembly/self-check. FAIL denotes verified MUST violation; formal FAIL leads to next Trial current 08 (direct route CONSOLIDATED + SINGLE_EXECUTION). Contract defect uses 09 rather than changing acceptance in 08. BLOCKED denotes required evidence/identity/environment unavailable; conditional 31 repair is limited to external test infrastructure outside fixed Candidate/Oracle. Prior evidence is immutable history (Git retains previous versions of canonical same-Trial reports). DELTA/Rxx require a specifically established execution route, not fallback to normal Pxx.

## 6. Verification and scientific execution

Select Unit/Component/Contract/real E2E/independent scientific repetition by guarantee and risk. Browser E2E follows [policy](40_operator_workflows/BROWSER_E2E_GATE_POLICY.md) and concrete 07; few critical cross-layer journeys, real current-source environment, semantic synchronization and diagnostics. Protect passed-Gate semantics and applicable common important regression. Compare baseline in comparable environment. Raw results vs disposition: NEW_REGRESSION, PRE_EXISTING_FAILURE, ENVIRONMENT_BLOCKED, NOT_VERIFIED, OUT_OF_SCOPE. Disposition requires evidence; same first assertion alone does not prove no new regression; mandatory missing evidence blocks. Maintain Transition Debt introduce/preserve/close and explicit future exit conditions, never infer debt closed from another PASS.

For long computations, register exact Candidate, independent Reference, runner/env, DGP/seed, fixed attempt count, failure denominator, threshold, stop/resume, resource budget before formal execution; obtain required science grant. Measure actual formal path CPU/wall/RSS and overhead with uncertainty reserve. Independent process produces durable logs/ledger/exit; Agent prepares and evaluates. No statistical acceptance on incomplete run. Cold mechanical failure mechanisms and Warm scientific repetition differ; paired equivalence, state contamination, diagnostics, denominator and Cold-specific failure-rate evidence before substitution. Batch/persistent/parallel adopt only on validity and measured benefit. If not adopted, record the deferral and re-evaluation trigger; obtain concrete method/environment measurements before adopting a different route, not as a prerequisite for the common template release. Actual Runner deployment, resource/failure budget and scientific equivalence remain execution-specific verification obligations. Individual scientific claims and thresholds are not changed by this workflow.

## 7. Instantiation, usage and history

Copy only active files listed by the selected template MANIFEST.json into a new work root for a new Run, using the Appendix §1 procedure. Do not copy historical _bkup/ or the template's own MANIFEST.json. Materialize fixed Prompt identity and matching tools with [Operator appendix](README_Appendix_HowToUse.md). Resolve all required contract placeholders before freeze; runtime formula labels may be described without unresolved template syntax. 31 repair is opt-in, otherwise omitted. Do not overwrite an existing instance or copy old grants. Maintain manifest of template files separately from instance content. Detailed layer guides: [00](00_enhance_background/README_00.md), [10](10_enhance_instruction/README_10.md), [20](20_implementation_reports/README_20.md), [30](30_test_report/README_30.md), [40](40_operator_workflows/README_40.md), [Structure](TEMPLATE_STRUCTURE.md). Historical versions are retained in Git and [90 change history](90_change_history/README_90.md).
