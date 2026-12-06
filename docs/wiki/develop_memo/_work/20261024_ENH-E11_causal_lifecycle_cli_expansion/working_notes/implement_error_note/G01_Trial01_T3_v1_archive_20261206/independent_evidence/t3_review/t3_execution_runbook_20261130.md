# G01 / Trial 01 正式 T3 起動と実行後の独立判定

今回の実行承認は CPU 48 core-hours、wall 50時間、集約 RAM 1 GiB、並列1。候補、DGP、K/R/n、seed、失敗分母、科学的合否条件は承認前登録に従う。実体を別の user service で照合し、正式 seed の生成なしで `IDENTITY_VERIFIED` を確認した。 [Owner 実行承認](owner_t3_execution_authorization_20261130.md) · [実効環境照合](execution_identity_check_20261130.json) · [正式実行対象登録](t3_registration.json)

## 起動

```bash
repo=/mnt/wsl/workspace/repositories/causal-atelier
review="$repo/docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion/30_test_report/G01/Trial01/t3_review"
systemd-run --user --unit=enh-e11-g01-trial01-t3 --property=Type=exec --property=Restart=no \
  /bin/bash "$review/run_t3_campaign.sh"
```

ローカルの systemd user manager が Codex のプロセスとは独立して起動・監督する。ホストと user manager を稼働させておく。Launcher は登録済みの単一出力先を確保し、手動の再起動や選択的再実行を行わない。Runner は別の cgroup で動き、CPU と wall、カーネルの集約メモリ上限、各試行15秒 timeout を監視する。途中で成績を閲覧せず、進捗は service 状態と ledger の行数で確認する。

```bash
systemctl --user status enh-e11-g01-trial01-t3.service enh-e11-g01-trial01-t3-worker.service
wc -l "$repo/_tmp_work/20261123_ENH_E11_working/G01_Trial01_T3_v1_formal/attempts.jsonl"
```

## 実行後

Launcher は Runner の終了後、別の評価コードで ledger の全行、ID、失敗分母、名前付き endpoint、33比較を検算する。独立結果を `G01_Trial01_T3_v1_formal_independent_decision.json` に、判定を `t3_formal_independent_decision.md`、Test Item 010、Gate 999 に記録する。完遂し全33比較と契約が通過した場合のみ PASS。INCONCLUSIVE、未完遂、資源停止、照合エラーは BLOCKED とし、証拠を保持する。 [Launcher](run_t3_campaign.sh) · [独立評価コード](t3_independent_audit.py)
