"""ข้อ 41 — |c| = |a + b| = 5 and |b| = |a + c| = √10, so 0 = 9 + 10 + 25 + 2S and S = −22.

``check`` builds the triangle of vectors; m is |a|."""
from math import sqrt

PARAMS = {'m': 3}
ANSWER = -22
VARIANTS = [{'m': 4}]


def solve(m=3):
    return -(m * m + 35) / 2


def check(m=3):
    # a = (m, 0), b = (u, v) with |b|² = 10 and |a + b|² = 25
    u = (25 - 10 - m * m) / (2 * m)
    v = sqrt(10 - u * u)
    a, b = (m, 0), (u, v)
    c = (-m - u, -v)
    return round(sum(p[0] * q[0] + p[1] * q[1] for p, q in ((a, b), (b, c), (c, a))), 9)
