"""ข้อ 6 — The legs are 1/(2 + √2), so the area is 1/(2(6 + 4√2)) = (3 − 2√2)/4.

``check`` finds the leg by halving; around is the perimeter."""
from math import hypot, sqrt

PARAMS = {'around': 1}
ANSWER = (3 - 2 * sqrt(2)) / 4
TOL = 1e-9
VARIANTS = [{'around': 2}]


def solve(around=1):
    return around ** 2 * (3 - 2 * sqrt(2)) / 4


def check(around=1):
    lo, hi = 0.0, float(around)
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if 2 * a + hypot(a, a) < around else (lo, a)
    return lo * lo / 2

