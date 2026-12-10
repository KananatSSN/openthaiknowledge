"""ข้อ 14 — with t = √(x − 2): (t² − 3t − 4)(t + 1) < 2(1 − t²) becomes (t + 1)(t − 3)(t + 2) < 0, so 0 ≤ t < 3: x ∈ [2, 11),
the form [a, b) (option 4).

The answer is (lo, hi, lo_closed, hi_closed). ``k``, ``c`` from (x − k√(x − 2) − c)(√(x − 2) + 1) < 6 − 2x. ``check`` scans x."""

PARAMS = {'k': 3, 'c': 6}
ANSWER = (2.0, 11.0, True, False)
VARIANTS = [{'k': 2}, {'c': 4}, {'k': 1, 'c': 3}]
TOL = 1e-7


def solve(k=3, c=6):
    import numpy as np
    # (t² + 2 − k t − c)(t + 1) − 2(1 − t²) < 0, t ≥ 0
    poly = np.polysub(np.polymul([1, -k, 2 - c], [1, 1]), [-2, 0, 2])
    roots = sorted(r.real for r in np.roots(poly) if abs(r.imag) < 1e-9 and r.real > 0)
    f = lambda t: np.polyval(poly, t)
    assert f(0) < 0 and len(roots) == 1
    t = roots[0]
    return (2.0, round(t * t + 2, 9), True, False)


def check(k=3, c=6):
    import math
    g = lambda x: (x - k * math.sqrt(x - 2) - c) * (math.sqrt(x - 2) + 1) - (6 - 2 * x)
    assert g(2) < 0
    lo, hi = 2.0, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(m) < 0 else (lo, m)
    assert all(g(lo + 0.5 + i) >= 0 for i in range(100))
    return (2.0, round(lo, 9), True, False)
