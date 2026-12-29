"""ข้อ 19 — (x + 3)² − (y + 7)² = 1: the foci are 2√2 apart on y = −7, so y = −5 or −9.

``check`` finds the foci from the distances and scans y."""
from math import hypot, sqrt

PARAMS = {'k': 2}                               # the area is k√2
ANSWER = 56
VARIANTS = [{'k': 3}, {'k': 1}]


def solve(k=2):
    return abs((-7 + k) ** 2 - (-7 - k) ** 2)


def check(k=2):
    # a point of the curve: x = −3 + √2, y = −6
    lo, hi = 1.0, 10.0
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if hypot(sqrt(2) + c, 1) - hypot(sqrt(2) - c, 1) < 2 else (lo, c)
    ys = [y for y in range(-40, 41) if abs(abs(-2 * lo * (y + 7)) / 2 - k * sqrt(2)) < 1e-9]
    return abs(ys[0] ** 2 - ys[1] ** 2)
