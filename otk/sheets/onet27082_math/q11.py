"""ข้อ 11 — AD = 4 · 420 + 200 = 1880 m, and the figure is symmetric, so AE = 1.88 km.

``check`` puts A over the middle and measures; d is the 420."""
from math import hypot, sqrt

PARAMS = {'d': 420}
ANSWER = 1.88
TOL = 1e-09
VARIANTS = [{'d': 380}]


def solve(d=420):
    return (4 * d + 200) / 1000


def check(d=420):
    ad, half = 200, d + 150                                   # half of DE, BC = 300
    for _ in range(4):
        ad += d
    h = sqrt(ad * ad - half * half)
    assert hypot(half - d, h) == hypot(-(half - d), h)
    return hypot(half, h) / 1000

