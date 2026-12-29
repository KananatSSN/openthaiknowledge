"""ข้อ 16 — 4 cos² θ − 11 cos θ − 3 = 0 gives cos θ = −¼; tan² θ − sec θ = 15 + 4.

``check`` finds θ by halving."""
from math import cos, pi, sin, tan

PARAMS = {'m': 11}
ANSWER = 19
VARIANTS = [{'m': 4}, {'m': -4}]


def solve(m=11):
    c = {11: -1 / 4, 4: -1 / 2, -4: 1 / 2}[m]
    return 1 / c ** 2 - 1 - 1 / c


def check(m=11):
    lo, hi = 1e-3, pi - 1e-3
    up = 1 if 4 * sin(lo) ** 2 + m * cos(lo) - 1 > 0 else -1
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if up * (4 * sin(t) ** 2 + m * cos(t) - 1) > 0 else (lo, t)
    return 1 / tan(lo + pi / 2) ** 2 + 1 / cos(lo - 3 * pi)
