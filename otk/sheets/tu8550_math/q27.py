"""ข้อ 27 — the six five-number sums total 5 × 192, so the numbers are 192 minus each sum: 14, 20, 33, 39, 41, 45; median 36 and mean 32 —
both statements hold (option 1).

The answer is the option. ``check`` solves the six equations with numpy."""

from fractions import Fraction

PARAMS = {'sums': (147, 151, 153, 159, 172, 178), 'med': 36, 'mean': 32}
ANSWER = 1
VARIANTS = [{'med': 35}, {'mean': 30}, {'med': 30, 'mean': 30}]


def solve(sums=(147, 151, 153, 159, 172, 178), med=36, mean=32):
    tot = Fraction(sum(sums), 5)
    xs = sorted(tot - s for s in sums)
    g1 = (xs[2] + xs[3]) / 2 == med
    g2 = tot / 6 == mean
    return {(True, True): 1, (False, False): 2, (True, False): 3, (False, True): 4}[(bool(g1), bool(g2))]


def check(sums=(147, 151, 153, 159, 172, 178), med=36, mean=32):
    import numpy as np
    A = np.ones((6, 6)) - np.eye(6)
    xs = sorted(np.linalg.solve(A, np.array(sums, float)))
    g1 = abs((xs[2] + xs[3]) / 2 - med) < 1e-9
    g2 = abs(sum(xs) / 6 - mean) < 1e-9
    return 1 if g1 and g2 else 2 if not g1 and not g2 else 3 if g1 else 4
