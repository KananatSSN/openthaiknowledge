"""ข้อ 46 — the integral of x^(3/2) + x^(−1/2) from 1 to 4 is 62/5 + 2.

``check`` adds strips."""
from fractions import Fraction as F
from math import isqrt, sqrt

PARAMS = {'b': 4}
ANSWER = F(72, 5)
TOL = 1e-7
VARIANTS = [{'b': 9}, {'b': 16}]


def solve(b=4):
    r = isqrt(b)
    return F(2, 5) * (r ** 5 - 1) + 2 * (r - 1)


def check(b=4):
    def g(x):
        return (x * x + 1) / sqrt(x)
    n = 2000
    h = (b - 1) / n
    return sum(h / 6 * (g(1 + i * h) + 4 * g(1 + (i + 0.5) * h) + g(1 + (i + 1) * h)) for i in range(n))
