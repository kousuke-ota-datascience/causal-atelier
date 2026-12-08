# Gate authority record — issue26-v1

## 1. Purpose

Gate-local 05_gate_authority.jsonは実効Freeze/role authorizationの唯一のruntime管理元である。06/07/Pxxはnormative content、20/30はexecution evidence、09/80はamendment history。05は進捗集約台帳ではなく、active Trialと許可の対象・範囲を参照する。Owner本人または実際のOwner決定を確認したOperatorだけが作成・更新する。Coding/Test Agentは自分のgrantを発行しない。Git SHAは内容同一性であり、Owner認証は権限管理・決定原文により確保する。署名/ACLがない場合は手続的分離である。本Workflowは信頼済みOperatorと分離したRoleを前提とし、独立Oracle/期待値/受入条件のCoding grantへの混入を禁止し、保護面とpost-commit scopeを検証する。独立期待値をCodingの規範入力にせず、変更は独立審査とOwner判断に結び付ける。共有checkoutの読取り可能性自体をセキュリティ欠陥と扱わない。

## 2. Issuance and update

1. 上位契約、06/07、必要Pxx、独立Oracle/expected/acceptance assetsとtransitive protected rootsをreviewする。実行scope、許可role、trial、candidate policy、allowed pathsを明示し、Ownerがexact target commitを承認する。Freezeのみとexecution grantを区別し、一つの決定で両方を明示してよい。
2. 承認されたtarget commitの後に実際のOwner decision原文をGitに記録し、そのdecision commit/pathを取得する。記録自体のSHAを自己参照しない。
3. template Gate directoryの05_gate_authority.example.jsonはschemaの空例である。実instanceでreviewed identityを記入し、以下のfieldを満たすJSONを05_gate_authority.jsonとして生成する。承認がなければgrantsを作らない。過去Runのgrantを転用しない。固定対象は現在のGitから確認できる正規pathを使用する。
4. current branchに非破壊的にcommit/pushし、各実行可能roleのreadinessを確認する。これはgrant issuanceの機械的確認であり科学PASSではない。真正な権限の確認と保護はOperatorの責務。未確定closureや権限は停止する。
5. 管理記録だけ更新してもprotected setsとgrantを変更しない。実質的変更時は09（必要時）と80に根拠・影響を残し、影響するset/grantのみを更新する。以前のrecordはGit historyで保持する。既存の有効grantで権限内のAgent再開は追加承認不要。

## 3. Schema

Top-level: schema_version=1, workflow_version=issue26-v1, repository=owner/repo, branch, work_root=repo-relative, run_id, gate_id, active_trial=01–99, acceptance_revoked=false/true, approvals object, protected_sets object, grants array.

- approvals[decision ID]: decision=APPROVED、target_commit=承認対象のfull SHA、decision_commit=Owner decisionを記録したfull SHA、decision_path=そのcommitに存在する原文path。targetはdecision commitのancestor。撤回された決定をAPPROVEDとして扱わない。
- protected_sets[scope ID]: approval_id、source_commit=対応approval.target_commit、paths=exact repo-relative file/directory roots array。scopeは必要なtransitive normative closureを覆う。mutable 05/20/30 report、editable internal DDを混在させない。symlink/submodule、未固定外部資料、globを暗黙に許容しない。別scopeに分ければ無関係変更で全認可を失効させずに済む。
- grants[]: role=single/package/assembly/test/repair/remediation/orchestrator/science、trial、package=Pxx（packageのみ）またはnull、state=ACTIVE/REVOKED、approval_id、protected_sets=scope IDs array、candidate_policy=NONE（coding/assembly/remediation/orchestrator）/ COMPLETION_REPORT またはexact candidate SHA（test/repair）、allowed_paths=array（file exact、directory prefixは末尾slash）。scienceはexact candidate SHA、registration_path、registration_commit=approval.target_commitを追加する。同一role/trial/packageのgrantはexactly one。許可範囲はOwnerがreviewし、広いnamespaceを無条件に認可しない。

Packageはassigned packageのsource/DD/自身のstatus/checkpoint等の必要pathのみ。AssemblyはCompletion Report等の自身のTrial evidenceのみ。Testは自身のTrialの30 evidenceのみ。canonical 999の書き込み権限を必ず含む。Scienceは登録されたraw experiment evidenceのみ、999を含めない。承認原文およびcurrent Trialのscience登録書を全Roleのwrite scopeから分離する。登録書は実体のある通常ファイルとし、raw output directoryとは分けるかexact output pathsを認可する。RepairはCandidate/固定Oracle/20/30 canonical reports外の明示test infrastructureだけ。Orchestratorは空allowed_paths。Coding roleは10/40/独立証拠・上位planningを変更しない。手続的write scopeをpost-commitで確認する。

## 4. Example values (illustrative, not executable)

```json
{
  "approvals": {"D1": {"decision": "APPROVED", "target_commit": "<actual full SHA>", "decision_commit": "<actual full SHA>", "decision_path": "<actual owner evidence path>"}},
  "protected_sets": {"S1": {"approval_id": "D1", "source_commit": "<actual target SHA>", "paths": ["<actual protected file/root>"]}},
  "grants": [{"role": "package", "trial": "01", "package": "P01", "state": "ACTIVE", "approval_id": "D1", "protected_sets": ["S1"], "candidate_policy": "NONE", "allowed_paths": ["<actual exact implementation path>", "<actual P01 status path>"]}]
}
```

## 5. Expiry and effective acceptance

Grant終了時はstateをREVOKEDにする。完了済み独立PASSは当時のAuthority record SHAとapproved protected setsを参照し、通常のgrant終了だけでは取消さない。受入の真正性・保証が失われた場合はacceptance_revoked=trueと実際のOwner判断を記録し、必要な再検証を行う。新Trialは明示的にactive_trialを更新し旧999を履歴化する。新Trialの権限は別に確立する。旧Candidateを置換する際は過去証拠をGitに保持し、実質変更に必要な再認可・再検証を行う。

PASSに限らずformal FAIL/BLOCKEDの後続routeも、999記載のAuthority record SHAにおける独立Test grant、当時のTrial・Candidate・07同一性を照合する。後からTest grantを有効化しても、当時の無権限判定を遡及的に正当化しない。FAILは実測Candidateの一致を要する。BLOCKEDで未実測の場合はTested Repository StateをNONEとする。
