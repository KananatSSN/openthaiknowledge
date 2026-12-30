"""ข้อ 12 — (x − 2)² = −56(y − 8): the vertex is (2, 8) and p = 14, so the directrix is y = 22 and meets the Y axis at (0, 22). The answer is y.

``check`` finds the line by equal distances at two points; k is the 56."""
from math import hypot

PARAMS = {'k': 56}
ANSWER = 22
VARIANTS = [{'k': 24}]


def solve(k=56):
    return 8 + k / 4


def check(k=56):
    lo, hi = 0.0, 100.0                                    # p: focus (2, 8 − p), directrix y = 8 + p
    y = 8 - 30 * 30 / k
    for _ in range(200):
        p = (lo + hi) / 2
        lo, hi = (p, hi) if hypot(30, y - 8 + p) > 8 + p - y else (lo, p)
    y2 = 8 - 7 * 7 / k
    assert abs(hypot(7, y2 - 8 + lo) - (8 + lo - y2)) < 1e-6
    return round(8 + lo, 6)
