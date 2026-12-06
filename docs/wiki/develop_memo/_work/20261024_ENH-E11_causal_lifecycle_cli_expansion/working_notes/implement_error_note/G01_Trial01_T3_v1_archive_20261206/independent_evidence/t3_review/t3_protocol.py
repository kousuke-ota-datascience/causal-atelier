"""Registered G01 T3 generator, named PAG reference, scoring and decisions."""
from hashlib import sha256
from math import isclose, sqrt

import numpy as np

N, REPLICATES, K = 2048, 6000, 33
FORMAL_ROOT, SMOKE_ROOT = 2026120101, 99107
ALPHA = .05 / K
Z = 2.9646471260225313
NAMES = ("obs Z", "obs X", "obs Y")  # semantic X, M, Z
CELLS = tuple((dgp, ci) for dgp in "OLM" for ci in ("fisherz", "chisq", "gsq"))
METRICS = {cell: ("EP", "R", "F", "A") if cell[0] != "M" else ("EP", "R", "F")
           for cell in CELLS}


def data(root, dgp, ci, replicate):
    kind = "G" if ci == "fisherz" else "D"
    key = f"G01|T3-v1|{root}|{dgp}|{kind}|{N}|{replicate}|data"
    digest = sha256(key.encode()).digest()
    words = np.frombuffer(digest, dtype="<u4").tolist()
    rng = np.random.Generator(np.random.PCG64DXSM(np.random.SeedSequence(words)))
    if kind == "G":
        u, v, e, l = rng.normal(size=(4, N))
        columns = {"O": (u, 2*u + 3*v + e, v),
                   "L": (2*u + e, 3*u + 3*v + l, v),
                   "M": (u, 2*u + v, 2*(2*u + v) + e)}[dgp]
    else:
        a, b, c, e = rng.random(size=(4, N))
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

    lower = metric != "F"
    threshold = .8 if lower else .1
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
    """Independently combine score-test and exact-tail cutoffs over all R candidates."""
    from scipy.stats import binom, norm

    if not isclose(norm.isf(ALPHA), Z, rel_tol=1e-14):
        raise RuntimeError("registered normal quantile mismatch")
    r = np.arange(3600, REPLICATES + 1)
    low_score = np.ceil(.8*r + Z*np.sqrt(.8*.2*r)).astype(int)
    high_score = np.floor(.1*r - Z*np.sqrt(.1*.9*r)).astype(int)
    low = np.maximum(low_score, binom.isf(ALPHA, r, .8).astype(int) + 1)
    # Exact guard is <=, including equality at the CDF boundary.
    quantile = binom.ppf(ALPHA, r, .1).astype(int)
    high = np.minimum(high_score, quantile - (binom.cdf(quantile, r, .1) > ALPHA))
    ep = binom.sf(low-1, r, .9)
    recall = binom.sf(low-1, r, .95)
    false = binom.cdf(high, r, .08)
    family = 1 - 15*(1-ep) - 9*(1-recall) - 9*(1-false)
    return {"min_r": int(r[np.flatnonzero(family >= .90)[0]]), "family_lower": float(family[-1]),
            "f_power": float(false[-1]), "pass_cutoffs": [int(low[-1]), int(high[-1])],
            "design_mcse": {str(p): sqrt(p*(1-p)/REPLICATES) for p in (.9, .95, .08)}}
