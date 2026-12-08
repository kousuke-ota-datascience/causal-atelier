"""NEW Run independent reference candidate; not approved or executable registration.
Historical independently authored generator/scorer retained as design input; C decision proposal.
No formal root, product imports or runner. Independent review required before protected Freeze.
"""
from hashlib import sha256
from math import isclose, sqrt

import numpy as np

N, REPLICATES, K = 2048, 500, 18
ALPHA = .05  # IUT of 18 mandatory comparisons, not simultaneous per-comparison FWER
Z = 1.6448536269514722
NAMES = ("obs Z", "obs X", "obs Y")  # semantic X, M, Z
CELLS = tuple((dgp, ci) for dgp in "OLM" for ci in ("fisherz", "chisq", "gsq"))
METRICS = {cell: ("EP", "F") for cell in CELLS}


def data(root, dgp, ci, replicate, *, campaign, n=N):
    if not campaign or campaign in ('T3-v1', 'old'):
        raise ValueError('fresh preregistered campaign identity required')
    if (dgp, ci) not in CELLS or n not in (512, 2048) or replicate < 0:
        raise ValueError('unsupported cell or replicate')
    kind = "G" if ci == "fisherz" else "D"
    key = f"ENH-E11-20261208-v2|G01|{campaign}|{root}|{dgp}|{kind}|{n}|{replicate}|data"
    digest = sha256(key.encode()).digest()
    words = np.frombuffer(digest, dtype="<u4").tolist()
    rng = np.random.Generator(np.random.PCG64DXSM(np.random.SeedSequence(words)))
    if kind == "G":
        u, v, e, l = rng.normal(size=(4, n))
        columns = {"O": (u, 2*u + 3*v + e, v),
                   "L": (2*u + e, 3*u + 3*v + l, v),
                   "M": (u, 2*u + v, 2*(2*u + v) + e)}[dgp]
    else:
        a, b, c, e = rng.random(size=(4, n))
        z = (b < .5).astype(int)
        root_x = (a < .5).astype(int)
        if dgp == "O":
            columns = (root_x, (c < .1 + .4*root_x + .4*z).astype(int), z)
        elif dgp == "L":
            x = (c < .1 + .8*root_x).astype(int)
            columns = (x, (e < .1 + .4*root_x + .4*z).astype(int), z)
        else:
            m = (c < .1 + .8*root_x).astype(int)
            columns = (root_x, m, (e < .1 + .8*m).astype(int))
    values = np.asarray(columns, dtype="<f8" if kind == "G" else "<i8").T
    return values.tolist(), digest.hex(), sha256(values.tobytes()).hexdigest()


def named_edge(a, b, left, right):
    return (a, b, left, right) if a < b else (b, a, right, left)


def reference(dgp):
    x, m, z = NAMES
    center = "CIRCLE" if dgp == "M" else "ARROW"
    return {named_edge(x, m, "CIRCLE", center), named_edge(z, m, "CIRCLE", center)}


def failure(dgp):
    return dict(EP=0, R=0, F=1, A=None if dgp == "M" else 0, precision=0.,
                recall=0., fpr=None, perfect_precision=0, exact_skeleton=0,
                unsupported_tail=None, unsupported_arrow=None, circle_retention=0.)


def score(dgp, nodes, edges):
    if tuple(nodes) != NAMES:
        raise ValueError("node identity/order mismatch")
    predicted = {}
    for a, b, left, right in edges:
        if (a not in nodes or b not in nodes or a == b
                or any(mark not in ("ARROW", "TAIL", "CIRCLE") for mark in (left, right))):
            raise ValueError("invalid edge")
        a, b, left, right = named_edge(a, b, left, right)
        if (a, b) in predicted:
            raise ValueError("duplicate adjacency")
        predicted[a, b] = (left, right)
    target = {(a, b): (left, right) for a, b, left, right in reference(dgp)}
    common = predicted.keys() & target.keys()
    false_edges = predicted.keys() - target.keys()
    circles = [(edge, i) for edge, marks in target.items() for i, mark in enumerate(marks) if mark == "CIRCLE"]
    arrows = [(edge, i) for edge, marks in target.items() for i, mark in enumerate(marks) if mark == "ARROW"]
    unsupported = {"TAIL": 0, "ARROW": 0}
    for edge, marks in predicted.items():
        for i, mark in enumerate(marks):
            if mark in unsupported and (edge not in target or target[edge][i] != mark):
                unsupported[mark] += 1
    return dict(EP=int(predicted == target), R=int(len(common) == 2), F=int(bool(false_edges)),
                A=int(all(predicted.get(edge, (None, None))[i] == "ARROW" for edge, i in arrows)) if arrows else None,
                precision=len(common) / len(predicted) if predicted else 0.,
                recall=len(common) / 2, fpr=float(len(false_edges)),
                perfect_precision=int(bool(predicted) and not false_edges),
                exact_skeleton=int(predicted.keys() == target.keys()),
                unsupported_tail=unsupported["TAIL"], unsupported_arrow=unsupported["ARROW"],
                circle_retention=sum(predicted.get(edge, (None, None))[i] == "CIRCLE"
                                     for edge, i in circles) / len(circles))


def decision(count, n, metric):
    from scipy.stats import binom

    if metric not in ("EP", "F") or n != REPLICATES or not isinstance(count, int) or not 0 <= count <= n:
        raise ValueError("not a complete proposed mandatory comparison")
    lower = metric == "EP"
    threshold = .8 if lower else .15
    p = count / n
    q = Z * Z / n
    center = (p + q/2) / (1 + q)
    half = Z * sqrt((p*(1-p) + q/4) / n) / (1 + q)
    lo, hi = center-half, center+half
    tail = binom.sf(count-1, n, threshold) if lower else binom.cdf(count, n, threshold)
    passes = (lo >= threshold if lower else hi <= threshold) and tail <= ALPHA
    fails = hi < threshold if lower else lo > threshold
    return dict(count=count, n=n, estimate=p, mcse=sqrt(p*(1-p)/n), wilson=[lo, hi],
                exact_tail=float(tail), verdict="PASS" if passes else "FAIL" if fails else "INCONCLUSIVE")


def design_audit():
    """Analytical C proposal check only; no generated outcomes."""
    from scipy.stats import binom, norm
    if not isclose(norm.isf(ALPHA), Z, rel_tol=1e-14):
        raise RuntimeError("normal quantile mismatch")
    ep_pass = [i for i in range(REPLICATES + 1) if decision(i, REPLICATES, "EP")["verdict"] == "PASS"]
    f_pass = [i for i in range(REPLICATES + 1) if decision(i, REPLICATES, "F")["verdict"] == "PASS"]
    ep, f = binom.sf(min(ep_pass)-1, REPLICATES, .9), binom.cdf(max(f_pass), REPLICATES, .08)
    return dict(pass_cutoffs=[min(ep_pass), max(f_pass)], family_lower=float(1-9*(1-ep)-9*(1-f)), design_mcse={str(p): sqrt(p*(1-p)/REPLICATES) for p in (.9,.08)})
