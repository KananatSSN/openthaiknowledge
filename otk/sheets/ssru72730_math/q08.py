"""ข้อ 1.8 — u = ⟨1, t, 1⟩ ⊥ v = ⟨c, 1, k⟩ (c = −2): c + t + k = 0, so k + t = −c = 2.

The answer is k + t. ``check`` picks several t, solves u·v = 0 for k by bisection, and reports k + t (the same for each t).
"""

PARAMS = {"c": -2.0}
ANSWER = 2.0
VARIANTS = [{"c": 0.0}, {"c": 5.0}, {"c": -0.5}]
TOL = 1e-9


def solve(c=-2.0):
    return -c


def check(c=-2.0):
    sums = []
    for t in (-3.0, 0.5, 7.0):
        lo, hi = -1000.0, 1000.0
        for _ in range(200):
            k = (lo + hi) / 2
            lo, hi = (k, hi) if c + t + k < 0 else (lo, k)
        sums.append((lo + hi) / 2 + t)
    assert max(sums) - min(sums) < 1e-9
    return sums[0]
