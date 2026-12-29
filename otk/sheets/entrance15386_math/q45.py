"""ข้อ 45 — OD = 7/√17 and AD = 11/√17, half their product.

``check`` finds D by halving and uses the cross product."""
from fractions import Fraction as F

PARAMS = {'a': (1, 3)}
ANSWER = F(77, 34)
TOL = 1e-6
VARIANTS = [{'a': (2, 3)}, {'a': (1, 5)}]


def solve(a=(1, 3)):
    return F(abs((4 * a[0] + a[1]) * (a[0] - 4 * a[1])), 34)


def check(a=(1, 3)):
    def far(t):
        return (4 * t - a[0]) ** 2 + (t - a[1]) ** 2
    lo, hi = -50.0, 50.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if far(m + 1e-4) < far(m - 1e-4) else (lo, m)
    return abs(a[0] * lo - a[1] * 4 * lo) / 2
