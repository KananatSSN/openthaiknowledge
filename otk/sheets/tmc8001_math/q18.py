"""ข้อ 18 — L₁ cuts the axes at 4 and 3, so L₂ cuts them at 8 and 3/2: slope −3/16.

``check`` uses two points of L₂; m is the factor 2 for the x-intercept."""
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = -3 / 16
VARIANTS = [{'m': 4}]


def solve(m=2):
    return -3 / 4 / (2 * m)


def check(m=2):
    p = (Fraction(12, 3) * m, 0)
    q = (0, Fraction(12, 4) / 2)
    return float((q[1] - p[1]) / (q[0] - p[0]))
