"""Audit a completed G01 Trial01 campaign without using the runner's scorer or statistics."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, zip_longest
import json
from math import isclose, sqrt
from pathlib import Path

from scipy.special import betainc


HERE = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text())


def digest(path):
    hasher = sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024**2), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def valid_digest(value):
    return isinstance(value, str) and len(value) == 64 and all(ch in "0123456789abcdef" for ch in value)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def compare(code, count, size, statistics):
    bound = statistics["f" if code == "F" else "ep_r_a"]
    p = count / size
    upper_metric = code == "F"
    t = bound["threshold"]
    z = statistics["z"]
    # Algebraically independent Wilson score inversion on the count scale.
    offset = z * sqrt(count*(size-count)/size + z*z/4)
    denominator = size + z*z
    lo, hi = ((count + z*z/2 + sign*offset) / denominator for sign in (-1, 1))
    if upper_metric:
        exact = 1. if count == size else float(betainc(size-count, count+1, 1-t))
        strength, wrong_direction = hi <= t, lo > t
    else:
        exact = 1. if count == 0 else float(betainc(count, size-count+1, t))
        strength, wrong_direction = lo >= t, hi < t
    alpha = statistics["single_tail_alpha"]
    passes = strength and exact <= alpha["numerator"] / alpha["denominator"]
    verdict = "PASS" if passes else "FAIL" if wrong_direction else "INCONCLUSIVE"
    count_rule = ("PASS" if count <= bound["pass_max"] else "FAIL" if count >= bound["fail_min"] else "INCONCLUSIVE"
                  ) if upper_metric else (
                      "PASS" if count >= bound["pass_min"] else "FAIL" if count <= bound["fail_max"] else "INCONCLUSIVE")
    require(verdict == count_rule, "registered integer cutoffs and independent statistical formula disagree")
    return dict(count=count, n=size, verdict=verdict, exact_tail=exact, estimate=p,
                mcse=sqrt(p*(1-p)/size), wilson=[lo, hi])


def scores(row, names, dgp):
    x, center, z = names
    true_edges = {frozenset((x, center)), frozenset((z, center))}
    collider = dgp in {"O", "L"}
    if row["status"] != "VALID_PAG":
        require(row["status"] in {"TIMEOUT", "TECHNICAL_FAILURE"} and bool(row["reason"]),
                "invalid status or missing failure reason")
        require("nodes" not in row and "edges" not in row and "graph_sha256" not in row,
                "failure carries a scientific result")
        return dict(EP=0, R=0, F=1, A=0 if collider else None, precision=0., recall=0., fpr=None,
                    perfect_precision=0, exact_skeleton=0, unsupported_tail=None,
                    unsupported_arrow=None, circle_retention=0.)
    require(row["nodes"] == names and not row["reason"] and row["eligible"] is True
            and not row["contract_violation"] and valid_digest(row["graph_sha256"]), "invalid valid-PAG metadata")
    marks = {}
    for a, b, at_a, at_b in row["edges"]:
        edge = frozenset((a, b))
        require(a != b and edge <= set(names) and edge not in marks
                and {at_a, at_b} <= {"TAIL", "ARROW", "CIRCLE"}, "invalid or duplicate PAG edge")
        marks[edge] = {a: at_a, b: at_b}
    truth = {edge: {node: "ARROW" if collider and node == center else "CIRCLE" for node in edge}
             for edge in true_edges}
    hits, false = len(true_edges & marks.keys()), len(marks.keys() - true_edges)
    extras = Counter(mark for edge, positions in marks.items() for node, mark in positions.items()
                     if truth.get(edge, {}).get(node) != mark)
    circles = [(edge, node) for edge, positions in truth.items() for node, mark in positions.items() if mark == "CIRCLE"]
    retained = sum(marks.get(edge, {}).get(node) == "CIRCLE" for edge, node in circles)
    return dict(EP=int(marks == truth), R=int(hits == 2), F=int(false > 0),
                A=int(all(marks.get(edge, {}).get(center) == "ARROW" for edge in true_edges)) if collider else None,
                precision=hits/len(marks) if marks else 0., recall=hits/2, fpr=float(false),
                perfect_precision=int(bool(marks) and false == 0),
                exact_skeleton=int(hits == 2 and false == 0), unsupported_tail=extras["TAIL"],
                unsupported_arrow=extras["ARROW"], circle_retention=retained/len(circles))


def assess(run, runner_exit, grant, accepted_interruption=None):
    registration_path = HERE / "t3_registration.json"
    registration = read(registration_path)
    registration_sha = digest(registration_path)
    grant_lines = grant.read_text().splitlines()
    require("T3_EXECUTION_AUTHORIZED" in grant_lines and f"T3_REGISTRATION_SHA256={registration_sha}" in grant_lines,
            "registered campaign approval mismatch")
    for name, expected in registration["identity"]["runner_files"].items():
        require(digest(HERE/name) == expected, f"runner source identity changed: {name}")
    ledger = run / "attempts.jsonl"
    result = dict(registration_sha256=registration_sha, owner_approval_sha256=digest(grant),
                  runner_exit=runner_exit, candidate=registration["identity"]["environment"]["candidate"],
                  test_item_010="BLOCKED", gate_999="BLOCKED", promotion="PROMOTION_NOT_ALLOWED")
    if not ledger.is_file():
        return dict(result, status="BLOCKED_PREREQUISITE", reason="runner did not open a ledger", attempted=0)
    result["ledger_sha256"] = digest(ledger)
    with ledger.open() as stream:
        result["attempted"] = sum(1 for _ in stream)
    planned = registration["planned_attempts"]
    result["planned"] = planned
    stopped = run / "stopped.json"
    if stopped.is_file():
        return dict(result, status=read(stopped)["status"], stop=read(stopped))
    require((run/"identity.json").is_file() and read(run/"identity.json") == registration["identity"],
            "missing or mismatched run identity")
    if result["attempted"] != planned or not (run/"summary.json").is_file():
        return dict(result, status="BLOCKED_INCOMPLETE", reason="incomplete ledger or missing final runner record")
    summary = read(run/"summary.json")
    require(summary["complete"], "runner reported incomplete execution")
    cap = registration["caps"]
    resource = summary["resource"]
    require(resource["cpu_s"] <= cap["aggregate_cpu_seconds"] and resource["wall_s"] <= cap["wall_seconds"]
            and all(resource[key] <= cap["max_ram_bytes"] for key in (
                "aggregate_rss_peak_bytes", "cgroup_memory_peak_bytes", "process_rss_peak_bytes"))
            and all(resource["memory_events"][key] == 0 for key in ("oom", "oom_kill", "max")),
            "campaign resource limit breached")
    r = registration["r"]
    names = registration["reference_nodes"]
    expected = ((cell, i) for cell in registration["cells"] for i in range(r))
    counts = {}
    shared = {}
    failure_counts = Counter()
    violations = 0
    with ledger.open() as stream:
        for pair, line in zip_longest(expected, stream):
            require(pair is not None and line is not None, "ledger length mismatch")
            cell, i = pair
            dgp, ci = cell["dgp"], cell["ci"]
            row = json.loads(line)
            require((row["dgp"], row["ci"], row["replicate"]) == (dgp, ci, i),
                    f"missing, duplicate or out-of-order attempt: {dgp}/{ci}/{i}")
            require(isinstance(row["contract_violation"], bool), "invalid contract violation flag")
            violations += row["contract_violation"]
            scored_row = row
            if (dgp, ci, i) == accepted_interruption:
                require(row["status"] == "INTERRUPTED" and row["reason"] == "signal 15",
                        "authorized interruption row mismatch")
                scored_row = dict(row, status="TECHNICAL_FAILURE")
            outcome = scores(scored_row, names, dgp)
            require(outcome == row["scores"], f"score mismatch: {dgp}/{ci}/{i}")
            if row["status"] != "VALID_PAG":
                failure_counts[row["status"] + ":" + row["reason"]] += 1
            stream_hash = row.get("stream_sha256")
            data_hash = row.get("data_sha256")
            if stream_hash is not None or data_hash is not None or row["status"] == "VALID_PAG":
                key = registration["rng"]["key"].replace("DGP", dgp).replace("distribution", cell["distribution"]).replace("replicate", str(i))
                require(stream_hash == sha256(key.encode()).hexdigest() and valid_digest(data_hash),
                        f"registered stream or dataset digest mismatch: {dgp}/{ci}/{i}")
                if cell["distribution"] == "D":
                    old = shared.setdefault((dgp, i), data_hash)
                    require(old == data_hash, f"paired binary dataset digest mismatch: {dgp}/{i}")
            item = counts.setdefault(f"{dgp}-{ci}", Counter())
            for code in cell["hard"]:
                item[code] += outcome[code]
    comparisons = {}
    for key, metrics in counts.items():
        observed = summary["cells"][key]
        require(observed["attempted"] == r and observed["counts"] == metrics, f"runner counts mismatch: {key}")
        for code, count in metrics.items():
            check = compare(code, count, r, registration["statistics"])
            supplied = observed["decisions"][code]
            require(check["verdict"] == supplied["verdict"]
                    and check["n"] == supplied["n"] and check["count"] == supplied["count"]
                    and isclose(check["exact_tail"], supplied["exact_tail"], rel_tol=1e-9, abs_tol=1e-12)
                    and all(isclose(a, b, abs_tol=1e-12) for a,b in zip(check["wilson"], supplied["wilson"])),
                    f"runner decision mismatch: {key}/{code}")
            comparisons[f"{key}/{code}"] = check
    require(len(comparisons) == registration["k"], "Hard comparison count mismatch")
    states = {item["verdict"] for item in comparisons.values()}
    status = "FAIL" if violations or "FAIL" in states else "PASS" if states == {"PASS"} else "INCONCLUSIVE"
    require(summary["status"] == status and runner_exit == (0 if status == "PASS" else 2), "runner exit/status mismatch")
    result.update(status=status, resource=resource, comparisons=comparisons,
                  contract_violations=violations, failures=dict(failure_counts))
    if status in {"PASS", "FAIL"}:
        # The registered SHA already identifies the 001–009/011–013 plus S09/B05 evidence.
        result.update(test_item_010=status, gate_999=status,
                      promotion="PROMOTION_ALLOWED" if status == "PASS" else "PROMOTION_NOT_ALLOWED")
    return result


def publish_markdown(report, decision_path):
    # The raw ledger remains in the campaign directory. The versioned report
    # records its digest and full statistical disposition for the audit trail.
    target = HERE / "t3_formal_independent_decision.md"
    lines = ["# G01 / Trial 01 T3 独立実行判定", ""]
    for key in ("status", "test_item_010", "gate_999", "promotion", "candidate",
                "registration_sha256", "owner_approval_sha256", "runner_exit",
                "ledger_sha256", "attempted", "planned", "contract_violations", "reason"):
        if key in report:
            lines.append(f"- {key} `{report[key]}`")
    if report.get("stop"):
        lines.append(f"- stop `{report['stop']}`")
    if report.get("comparisons"):
        lines.extend(["", "| セル・比較 | 件数 | 分母 | Wilson 下限 | Wilson 上限 | exact tail | 判定 |",
                      "| --- | ---: | ---: | ---: | ---: | ---: | --- |"])
        for key, value in report["comparisons"].items():
            lo, hi = value["wilson"]
            lines.append(f"| {key} | {value['count']} | {value['n']} | {lo:.10g} | {hi:.10g} | "
                         f"{value['exact_tail']:.10g} | {value['verdict']} |")
    lines.extend(["", f"詳細 JSON `{decision_path}`。", ""])
    with target.open("x") as output:
        output.write("\n".join(lines))
    for file, key in (("ENH-E11-G01_01__010_graph_a_reference.md", "test_item_010"),
                      ("ENH-E11-G01_01__999_gate_decision.md", "gate_999")):
        with (HERE.parent/file).open("a") as output:
            output.write("\n## 正式 T3 終了後の独立判定\n\n")
            output.write(f"**{report[key]}**（`{report['status']}`）。")
            output.write(f"`{report['promotion']}`。 ")
            output.write("[正式 T3 独立判定](t3_review/t3_formal_independent_decision.md)\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("runner_exit", type=int)
    parser.add_argument("owner_approval", type=Path)
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    try:
        report = assess(args.run, args.runner_exit, args.owner_approval)
    except (OSError, ValueError, KeyError, TypeError) as error:
        report = dict(status="AUDIT_BLOCKED", reason=str(error), test_item_010="BLOCKED",
                      gate_999="BLOCKED", promotion="PROMOTION_NOT_ALLOWED")
    path = args.run.with_name(args.run.name + "_independent_decision.json")
    with path.open("x") as output:
        json.dump(report, output, indent=2, sort_keys=True, allow_nan=False)
        output.write("\n")
    if args.publish:
        publish_markdown(report, path)
    print(f"{report['status']} {path}", flush=True)
    return 0 if report["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
