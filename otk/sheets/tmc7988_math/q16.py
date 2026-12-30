"""ข้อ 16 — TMC and AMB are similar with (CM : BM)² = 1 : 5, and AMB has the area 1/2: 1/10.

``check`` finds T with coordinates; k is CM as a part of CA."""
from math import isclose

PARAMS = {'k': 0.5}
ANSWER = 0.1
TOL = 1e-9
VARIANTS = [{'k': 0.25}]


def solve(k=0.5):
    m = 1 - k                                                   # AM when AB = 1; the areas count with AB·AC/2 = 1
    return m * k * k / (1 + m * m)


def check(k=0.5):
    s = 2 ** 0.5
    b, c, m = (s, 0.0), (0.0, s), (0.0, s * (1 - k))
    d = (m[0] - b[0], m[1] - b[1])
    t = ((c[0] - b[0]) * d[0] + (c[1] - b[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    p = (b[0] + t * d[0], b[1] + t * d[1])
    assert t > 1 and isclose((p[0] - c[0]) * d[0] + (p[1] - c[1]) * d[1], 0, abs_tol=1e-9)
    return abs((p[0] - m[0]) * (c[1] - m[1]) - (p[1] - m[1]) * (c[0] - m[0])) / 2

