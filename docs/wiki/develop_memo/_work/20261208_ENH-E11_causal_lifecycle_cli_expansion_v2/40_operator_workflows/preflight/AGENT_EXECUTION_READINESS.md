# Agent Execution Readiness — issue26-v1

## 1. Purpose and trust boundary

Operatorはinstance内のtools/validate_agent_execution_readiness.pyを実行して、正しい実行Role/Run/Gate/Trial/Package、trusted Owner grant、必要な固定契約と依存証拠を一意に確認する。これは機械的eligibilityであり、Owner本人認証、完全な意味論審査、製品/科学PASSではない。Owner/operatorが権限を保護し、実際のOwner決定とreviewed transitive closureから05を作成する。

## 2. Commands

各instance Entry Promptにあるcommandを使用する。--work-rootは実instance、--modeはsingle/package/assembly/test/repair/remediation/orchestrator/science、--gate-id Gxx、--trial-no 01–99、packageのみ--package-id Pxx。clean branchとremote HEAD一致が必要。GitHub remote URLはHTTPSまたはSSH。actual currentをstart SHAとして保存し、commit後push前に同じcommandへ--check-from START_SHAを指定する。後者はpreflight時の権限と各execution commitの変更範囲を検証し、非線形履歴を停止する。

## 3. Canonical read-set

- instance Promptのfixed identity、Git branch/remote/worktree。
- Gate-local 05_gate_authority.json、canonical 06/07、required Pxxのmetadata、必要なprotected sets、依存Gateの有効999とPackage checkpoint、Roleに応じたCompletion/08/blocked 999/registration。
- 06/07の歴史的DRAFT/FROZEN表示は判定に使わない。P00、Gate README、review indexはHuman authoring/audit資料。Coding Agentのnormative inputはassigned contractのみ。toolによる07同一性確認は独立期待値をCoding Agentへ開示しない。

## 4. Mandatory checks

1. identity・instance version・clean synchronized branch、唯一の正本、materialized required contracts。
2. active_trial、実効Role grant、approved source commit・decision evidence・protected path/type/mode/blob/treeの同一性、依存閉包のcoverage、許容変更path。
3. 06 execution mode/required packages/Depends on、Pxx Gate/Package/Depends on・isolation・checkpoint paths、依存循環の排除。
4. assigned dependency checkpointと現在の保証面、Assemblyの全checkpoint/ancestry、testのCompletionとexact Candidate/required contract/candidate surface。
5. upstream PASSのactive Trial、過去test時のAuthority record SHA、当時のgrant、07 identity、現在のprotected/guarantee paths。grantの通常終了だけでは受入を取消さない。explicit acceptance_revoked、契約/保証面変更、new Trialは停止。
6. formal FAIL後の08、BLOCKED same-Trial repair（instance/role/分類/identity条件）、science registration commitとexact Candidate。適用不能routeはBLOCKED。
7. post-commit scope：startから各commitで実際に変更したpath、許可範囲、正本隔離。最終diffが同じでも途中の権限外変更を許容しない。pushはOperator/Agentが非強制で行いremoteを確認する。

## 5. Decision

exit 0 + OVERALL: READY_FOR_AGENT_EXECUTIONのみ対象Roleを開始できる。exit 0 + OVERALL: WRITE_SCOPE_VERIFIEDのみ事前確認された差分をpushできる。exit 2/BLOCKED、実行例外、remote不明、未解決identityは停止して具体的原因・最小必要actionを報告する。必須環境/科学検証は07の実行時に別途成立を確認する。readinessをGate PASSへ転用しない。

## 6. Verification

Developer checks: tools directoryでpython -m unittest -v。synthetic Git fixtureはOwner承認真正性、実GitHub remote、実独立環境、科学的保証を証明しない。release/instance authoring reviewで必要な運用確認を行う。

Package dependency requires canonical status **and** canonical implementation checkpoint report with matching Run/Gate/Trial/Package/complete checkpoint SHA. Empty/unresolved or duplicate report headers are blocked. Fetch/push URLs must each be unique and identify the declared repository. Approved decision sources and current Trial science registration are outside all role write scopes; separate registration from writable raw output.

Historical 999 identity is checked for PASS, formal FAIL and BLOCKED continuation: active Trial at the recorded test-start authority commit, prior effective test grant (including write scope for the canonical 999), approved 07 and fixed Candidate identity. PASS/FAIL require an exact tested Candidate; BLOCKED may record NONE when execution did not occur, or the actual observed commit when identity audit failed. For consolidated 08, confirm the historical FAIL before remediation and again before testing the replacement Candidate; 07 remains unchanged. Missing or invalid historical authority is not an eligible continuation.
