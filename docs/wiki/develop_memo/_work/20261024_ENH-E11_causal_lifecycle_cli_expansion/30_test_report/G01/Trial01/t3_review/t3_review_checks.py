"""Independent analytic and runner preflight controls. No formal stream is used."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
from math import comb, isclose
import json
from pathlib import Path
from struct import unpack
import sys
from tempfile import TemporaryDirectory

import numpy as np

from t3_protocol import (
    ALPHA, CELLS, K, METRICS, N, NAMES, REPLICATES, SMOKE_ROOT, data, decision, design_audit,
    failure, score,
)
from t3_runner import aggregate


def bern(value, p):
    return p if value else 1-p


def oracle():
    """Derive covariances from structural coefficients and binary mass by factorization."""
    coefficients = {
        "O": ((1, 0, 0, 0), (2, 3, 1, 0), (0, 1, 0, 0)),
        "L": ((2, 0, 1, 0), (3, 3, 0, 1), (0, 1, 0, 0)),
        "M": ((1, 0, 0, 0), (2, 1, 0, 0), (4, 2, 1, 0)),
    }
    expected_mass = {
        "O": (40, [9, 5, 1, 5, 5, 1, 5, 9]),
        "L": (200, [43, 23, 7, 27, 27, 7, 23, 43]),
        "M": (200, [81, 9, 1, 9, 9, 1, 9, 81]),
    }
    result = {}
    for dgp, coefficients_by_node in coefficients.items():
        cov = [[sum(x*y for x, y in zip(a, b)) for b in coefficients_by_node]
               for a in coefficients_by_node]
        mass = {}
        for x, m, z in product((0, 1), repeat=3):
            if dgp == "O":
                p = bern(m, Q(1+4*x+4*z, 10))/4
            elif dgp == "L":
                p = sum(bern(x, Q(1+8*h, 10))*bern(m, Q(1+4*h+4*z, 10)) for h in (0, 1))/4
            else:
                p = bern(m, Q(1+8*x, 10))*bern(z, Q(1+8*m, 10))/2
            mass[x, m, z] = p
        denominator, numerators = expected_mass[dgp]
        assert list(mass.values()) == [Q(p, denominator) for p in numerators]
        assert min(mass.values()) > 0 and sum(mass.values()) == 1
        gaussian_ci, binary_ci = [], []
        for i, j in combinations(range(3), 2):
            k = 3-i-j
            if cov[i][j] == 0:
                gaussian_ci.append((i, j, "marginal"))
            if cov[i][j]*cov[k][k] == cov[i][k]*cov[k][j]:
                gaussian_ci.append((i, j, k))
            for conditioned in (False, True):
                independences = []
                for v in ((0, 1) if conditioned else (None,)):
                    a, b, c, d = [sum(prob for row, prob in mass.items() if row[i] == x
                                     and row[j] == y and (v is None or row[k] == v))
                                  for x, y in product((0, 1), repeat=2)]
                    independences.append(a*d == b*c)
                if all(independences):
                    binary_ci.append((i, j, k if conditioned else "marginal"))
        assert gaussian_ci == binary_ci == [(0, 2, 1 if dgp == "M" else "marginal")]
        result[dgp] = dict(covariance=cov, binary_mass=[str(p) for p in mass.values()], ci=gaussian_ci)
    # Independent named orientation expectations in unsorted order.
    x, m, z = NAMES
    for dgp in "OLM":
        center = "CIRCLE" if dgp == "M" else "ARROW"
        expected = [(x, m, "CIRCLE", center), (m, z, center, "CIRCLE")]
        assert score(dgp, NAMES, expected)["EP"] == 1
    return result


def seed_and_scores():
    x, m, z = NAMES
    valid = [(m, x, "ARROW", "CIRCLE"), (z, m, "CIRCLE", "ARROW")]
    wrong_circle = [(m, x, "ARROW", "TAIL"), valid[1]]
    wrong_mediator = [(m, x, "ARROW", "CIRCLE"), (z, m, "CIRCLE", "CIRCLE")]
    assert score("O", NAMES, valid)["EP"] == 1
    result = score("O", NAMES, wrong_circle)
    assert (result["EP"], result["A"], result["R"], result["F"], result["unsupported_tail"],
            result["circle_retention"]) == (0, 1, 1, 0, 1, .5)
    result = score("M", NAMES, wrong_mediator)
    assert (result["EP"], result["A"], result["unsupported_arrow"], result["circle_retention"]) == (0, None, 1, .75)
    result = score("O", NAMES, valid + [(x, z, "TAIL", "ARROW")])
    assert (result["EP"], result["R"], result["F"], result["A"], result["fpr"]) == (0, 1, 1, 1, 1.)
    assert [score("O", NAMES, [])[k] for k in ("EP", "R", "A", "F", "precision")] == [0, 0, 0, 0, 0]
    assert [failure("O")[k] for k in ("EP", "R", "A", "F")] == [0, 0, 0, 1]
    for nodes, edges in ((NAMES, valid + [(x, m, "CIRCLE", "ARROW")]),
                         (NAMES, [(x, m, "STAR", "TAIL")]), (NAMES[::-1], valid)):
        try:
            score("O", nodes, edges)
        except ValueError:
            continue
        raise AssertionError("malformed graph was credited")
    observed = {}
    for dgp, ci in CELLS:
        rows, digest, data_hash = data(SMOKE_ROOT, dgp, ci, 0)
        kind = "G" if ci == "fisherz" else "D"
        independently_keyed = f"G01|T3-v1|{SMOKE_ROOT}|{dgp}|{kind}|2048|0|data".encode()
        raw = sha256(independently_keyed).digest()
        assert raw.hex() == digest
        rng = np.random.default_rng(np.random.PCG64DXSM(np.random.SeedSequence(unpack("<8I", raw))))
        if kind == "G":
            a, b, c, d = [rng.normal(size=N) for _ in range(4)]
            expected = {"O": (a, a+a+b+b+b+c, b),
                        "L": (2*a+c, 3*a+3*b+d, b), "M": (a, 2*a+b, 4*a+2*b+c)}[dgp]
            # Tolerance for algebraic rearrangement in independent formula.
            assert np.allclose(rows, np.column_stack(expected), rtol=0, atol=4e-15)
        else:
            a, b, c, e = [rng.random(N) for _ in range(4)]
            oracle_rows = []
            for u, v, w, l in zip(a, b, c, e):
                x, z = int(u < .5), int(v < .5)
                if dgp == "O":
                    m = int(w < ((.1, .5), (.5, .9))[x][z])
                elif dgp == "L":
                    h = x
                    x = int(w < (.1, .9)[h])
                    m = int(l < ((.1, .5), (.5, .9))[h][z])
                else:
                    m = int(w < (.1, .9)[x])
                    z = int(l < (.1, .9)[m])
                oracle_rows.append([x, m, z])
            assert rows == oracle_rows
        assert data(SMOKE_ROOT, dgp, ci, 0)[2] == data_hash
        observed[dgp, ci] = (digest, data_hash)
    assert len({observed[d, ci][0] for d, ci in CELLS}) == 6
    assert all(observed[d, "chisq"] == observed[d, "gsq"] for d in "OLM")
    assert sum(map(len, METRICS.values())) == K and all("A" not in METRICS["M", ci] for _, ci in CELLS)
    return {"controls": "named-edge order, wrong-circle, wrong-mediator, false-edge, empty, failure, invalid, duplicates, RNG"}


def exact_tail(n, k, numerator, denominator, upper):
    # Independent integer arithmetic, same probability with no floating-point rounding.
    indices = range(k, n+1) if upper else range(k+1)
    total = sum(comb(n, i)*numerator**i*(denominator-numerator)**(n-i) for i in indices)
    return Q(total, denominator**n)


def statistics():
    out = {}
    for metric, boundaries in {"EP": ((4708, 4709), (4891, 4892)),
                               "F": ((531, 532), (668, 669))}.items():
        expected = ("FAIL", "INCONCLUSIVE", "INCONCLUSIVE", "PASS") if metric == "EP" else (
            "PASS", "INCONCLUSIVE", "INCONCLUSIVE", "FAIL")
        observed = [decision(i, REPLICATES, metric) for pair in boundaries for i in pair]
        assert tuple(value["verdict"] for value in observed) == expected
        for i in (4891, 4892) if metric == "EP" else (531, 532):
            numerator, denominator, upper = (4, 5, True) if metric == "EP" else (1, 10, False)
            p = exact_tail(REPLICATES, i, numerator, denominator, upper)
            got = decision(i, REPLICATES, metric)
            assert isclose(got["exact_tail"], float(p), rel_tol=1e-12)
            assert (p <= Q(1, 660)) == (got["verdict"] == "PASS")
        out[metric] = observed
    design = design_audit()
    assert design["min_r"] == 5723 and design["pass_cutoffs"] == [4892, 531]
    assert isclose(design["family_lower"], .9299584710190489, rel_tol=1e-12)
    assert isclose(ALPHA, 1/660)
    return {"boundary_checks": out, "design": design}


def ledger_checks():
    with TemporaryDirectory() as temp:
        path = Path(temp) / "rows"
        cell = ("O", "fisherz")
        report = dict(dgp=cell[0], ci=cell[1], replicate=0, scores=failure("O"),
                      eligible=False, reason="SYNTHETIC", status="TECHNICAL_FAILURE",
                      contract_violation=False, resources={"attempt_wall_s": 1, "attempt_cpu_s": 1})
        line = json.dumps(report) + "\n"
        path.write_text(line)
        result, complete = aggregate(path, {cell: 2}, evaluate=True)
        assert not complete and "decisions" not in result["O-fisherz"]
        assert result["O-fisherz"]["counts"]["F"] == 1
        valid = dict(report, replicate=1, status="VALID_PAG", eligible=True, reason=None,
                     scores=score("O", NAMES, []))
        path.write_text(line + json.dumps(valid) + "\n")
        synthetic, complete = aggregate(path, {cell: 2}, evaluate=True)
        item = synthetic["O-fisherz"]
        assert complete and item["eligible"] == 1 and item["attempted"] == 2
        assert item["counts"] == {"EP": 0, "R": 0, "A": 0, "F": 1}
        assert item["decisions"]["F"]["n"] == 2
        assert item["diagnostics"]["fpr"] == {"n": 1, "mean": 0., "mcse": None}
        path.write_text(line + line)
        try:
            aggregate(path, {cell: 2}, evaluate=True)
        except RuntimeError:
            return {"partial_ledger": "no decision", "duplicate": "rejected", "complete_denominator": 2}
        raise AssertionError("duplicate ledger key accepted")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        path = Path(sys.argv[1])
        rows = [json.loads(line) for line in (path/"attempts.jsonl").read_text().splitlines()]
        summary = json.loads((path/"summary.json").read_text())
        assert len({(r["dgp"], r["ci"], r["replicate"]) for r in rows}) == len(rows) == 11
        assert summary["status"] == "SMOKE_COMPLETE"
        assert sum(r["status"] == "VALID_PAG" for r in rows) == 9
        assert not any(r["contract_violation"] for r in rows)
        failures = {r["status"]: r for r in rows if r["status"] != "VALID_PAG"}
        assert failures["TIMEOUT"]["scores"] == failure("O")
        assert failures["TECHNICAL_FAILURE"]["reason"] == "UNSUPPORTED_COMBINATION"
        assert failures["TECHNICAL_FAILURE"]["eligible"] is False
        assert failures["TECHNICAL_FAILURE"]["scores"] == failure("M")
        assert all("decisions" not in item for item in summary["cells"].values())
        print("cold smoke ledger: 11 unique rows; 9 valid, 1 timeout, 1 ineligible; no formal decisions")
    else:
        print(json.dumps({"oracle": oracle(), "scoring_and_rng": seed_and_scores(),
                          "statistics": statistics(), "ledger": ledger_checks()}, sort_keys=True))
