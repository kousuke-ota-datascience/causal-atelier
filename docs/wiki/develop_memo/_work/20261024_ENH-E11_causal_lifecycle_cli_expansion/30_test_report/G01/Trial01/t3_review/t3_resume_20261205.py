"""Continue the authorized interrupted G01 T3 campaign without replaying an ID."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys

import t3_runner as runner


HERE = Path(__file__).resolve().parent
PREFIX_SHA = "18885ecf33abbbca8bb6ea56d32a01fd096a8074a678b3ecac0b9ced92dd34e3"
REGISTRATION_SHA = "014d105d3e5f76a9902feaa8ac4b0a138acd4ad3c89adedf8f852152a35fba9a"
RESUME_INDEX = 2270
INTERRUPTED = ("O", "fisherz", 2269)
# Round the systemd cgroup's final consumption (3993.517 CPU and 4082.666 wall) upward.
CPU_USED, WALL_USED = 3994, 4083


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def preserve_prefix(ledger):
    with ledger.open("rb") as source:
        prefix = b"".join(source.readline() for _ in range(RESUME_INDEX))
        has_tail = bool(source.read(1))
    require(sha256(prefix).hexdigest() == PREFIX_SHA and prefix.endswith(b"\n"),
            "formal ledger prefix identity mismatch")
    for i, line in enumerate(prefix.splitlines()):
        row = json.loads(line)
        require((row["dgp"], row["ci"], row["replicate"]) == ("O", "fisherz", i),
                "unexpected ledger prefix ID")
    require(row["status"] == "INTERRUPTED" and row["reason"] == "signal 15",
            "unexpected interrupted row")
    return row["resources"], has_tail


def atomic_json(path, value):
    temporary = path.with_suffix(".tmp")
    with temporary.open("x") as file:
        runner.record(file, value)
    temporary.replace(path)


def run(candidate, out, audit_only, exit_code):
    reg = HERE / "t3_registration.json"
    require(runner.sha(reg) == REGISTRATION_SHA, "registered identity changed")
    registration = json.loads(reg.read_text())
    grant = HERE / "owner_t3_execution_authorization_20261130.md"
    ledger = out / "attempts.jsonl"
    prior, has_tail = preserve_prefix(ledger)
    if audit_only:
        import t3_independent_audit as audit

        try:
            report = audit.assess(out, exit_code, grant, accepted_interruption=INTERRUPTED)
        except (OSError, ValueError, KeyError, TypeError) as error:
            report = dict(status="AUDIT_BLOCKED", reason=str(error), test_item_010="BLOCKED",
                          gate_999="BLOCKED", promotion="PROMOTION_NOT_ALLOWED")
        report.update(interrupted_row=list(INTERRUPTED), resumed_from=RESUME_INDEX,
                      prior_ledger_sha256=PREFIX_SHA, prior_cpu_s=CPU_USED, prior_wall_s=WALL_USED)
        decision_path = out.with_name(out.name + "_independent_decision.json")
        atomic_json(decision_path, report)
        audit.publish_markdown(report, decision_path)
        return 0 if report["status"] == "PASS" else 2

    status_file = out / "stopped.json"
    require(not has_tail and status_file.read_bytes() == b"" and not (out/"summary.json").exists(),
            "campaign is not at the approved restart boundary")
    require(json.loads((out/"identity.json").read_text()) == registration["identity"],
            "original run identity mismatch")
    require(f"T3_REGISTRATION_SHA256={REGISTRATION_SHA}" in grant.read_text().splitlines(),
            "original approval does not match")
    resume_grant = HERE / "owner_t3_continuation_20261205.md"
    require("T3_CONTINUATION_AUTHORIZED" in resume_grant.read_text().splitlines(),
            "continuation approval was not recorded")
    env = os.environ.copy()
    env.update({key: "1" for key in runner.THREAD_VARS})
    env.update(PYTHONPATH=str(candidate/"src"), PYTHONDONTWRITEBYTECODE="1",
               PYTHONNOUSERSITE="1", PYTHONHASHSEED="0")
    os.environ.update({key: "1" for key in runner.THREAD_VARS})
    cap = registration["caps"]
    runner.monitor = monitor = runner.CgroupMonitor(runner.Limits(
        cpu=cap["aggregate_cpu_seconds"]-CPU_USED, wall=cap["wall_seconds"]-WALL_USED,
        memory=cap["max_ram_bytes"], reserve=cap["global_stop_reserve_seconds"]))
    runner.install_stop_handlers()
    from t3_protocol import CELLS, FORMAL_ROOT, REPLICATES, design_audit

    design = design_audit()
    require(design == registration["statistics"]["design"], "registered design mismatch")
    actual = runner.identity(candidate, env, monitor)
    require(registration["identity"] == actual, "resumed effective runtime identity mismatch")
    atomic_json(out/"resume_identity.json", actual)
    status_file.rename(out/"stopped_initial_incomplete.json")
    planned = dict.fromkeys(CELLS, REPLICATES)
    try:
        with ledger.open("a") as stream:
            for cell_no, (cell, n) in enumerate(planned.items()):
                for i in range(RESUME_INDEX if cell_no == 0 else 0, n):
                    row, stop = runner.measured_attempt(FORMAL_ROOT, cell, i, monitor, candidate, env)
                    runner.record(stream, row)
                    if stop:
                        raise stop
        monitor.sample()
        cells, complete = runner.aggregate(ledger, planned, evaluate=True)
        require(complete, "ledger is incomplete")
        verdicts = [d["verdict"] for item in cells.values() for d in item["decisions"].values()]
        require(len(verdicts) == 33, "registered comparison count mismatch")
        violation = any(item["contract_violations"] for item in cells.values())
        status = ("FAIL" if violation or "FAIL" in verdicts else
                  "PASS" if all(v == "PASS" for v in verdicts) else "INCONCLUSIVE")
        resource = monitor.sample()
        resource["cpu_s"] += CPU_USED
        resource["wall_s"] += WALL_USED
        for key in ("aggregate_rss_peak_bytes", "process_rss_peak_bytes", "cgroup_memory_peak_bytes"):
            resource[key] = max(resource[key], prior[key])
        atomic_json(out/"summary.json", dict(status=status, complete=complete, cells=cells,
                                             design=design, resource=resource))
        return 0 if status == "PASS" else 2
    except (OSError, ValueError, RuntimeError) as error:
        status = ("RESOURCE_BLOCKED" if isinstance(error, runner.ResourceBlocked) else
                  "BLOCKED_INCOMPLETE" if isinstance(error, runner.Interrupted) else "BLOCKED_PREREQUISITE")
        atomic_json(status_file, dict(status=status, reason=str(error)))
        print(f"{status} {error}", file=sys.stderr, flush=True)
        return 2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--audit", type=int)
    args = parser.parse_args()
    sys.exit(run(args.candidate.resolve(), args.out.resolve(), args.audit is not None, args.audit))
