"""ข้อ 28 — f = 2x − 2, so h′(3) = f′g + fg′ = 4 + 4.

``check`` uses the straight line for g and a difference quotient."""
from fractions import Fraction as F

PARAMS = {'m': 2, 'f0': -2, 'g': 2, 'dg': 1}
ANSWER = 8
VARIANTS = [{'dg': 3}, {'f0': 1}]


def solve(m=2, f0=-2, g=2, dg=1):
    return m * g + (3 * m + f0) * dg


def check(m=2, f0=-2, g=2, dg=1):
    def h(x):
        return (m * x + f0) * (g + dg * (x - 3))
    e = F(1, 1000)
    return (h(3 + e) - h(3 - e)) / (2 * e)
