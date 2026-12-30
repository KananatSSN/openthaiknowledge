"""ข้อ 13 — The centre is (2, 3) and the foot of the perpendicular on the line is (0, −2): 0 − 8 + 5 = −3.

``check`` finds the nearest point by ternary search; k is the 10 of the line."""
from math import hypot

PARAMS = {'k': 10}
ANSWER = -3
VARIANTS = [{'k': 39}]


def solve(k=10):
    t = (19 + k) / 29
    return 3 * (2 - 2 * t) + 4 * (3 - 5 * t) + 5


def check(k=10):
    def y(x):
        return -(2 * x + k) / 5
    lo, hi = -100.0, 100.0
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if hypot(a - 2, y(a) - 3) < hypot(b - 2, y(b) - 3) else (a, hi)
    return round(3 * lo + 4 * y(lo) + 5, 5)
