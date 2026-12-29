"""ข้อ 23 — the curve is above the axis from 0 to 1: 1/3 − 3/2 + 2.

``check`` adds strips where the curve is positive."""
from fractions import Fraction as F

PARAMS = {'roots': (1, 2)}
ANSWER = F(5, 6)
VARIANTS = [{'roots': (1, 3)}, {'roots': (2, 3)}]


def solve(roots=(1, 2)):
    p, q = roots
    return F(p ** 3, 3) - F((p + q) * p * p, 2) + p * q * p


def check(roots=(1, 2)):
    p, q = roots
    n, s = 12, F(0)
    for i in range(n * q):                      # Simpson's rule, exact for a quadratic
        a, b = F(i, n), F(i + 1, n)
        v = [(x - p) * (x - q) for x in (a, (a + b) / 2, b)]
        if min(v) >= 0:
            s += (v[0] + 4 * v[1] + v[2]) / (6 * n)
    return s
