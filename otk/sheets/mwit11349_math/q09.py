"""ข้อ 9 — a 25 m ladder standing between two buildings reaches 20 m on one (foot 15 m away) and 24 m on the other (7 m): 15 + 7 = 22 m apart.

The answer is the distance. ``check`` slides the foot along and finds where the ladder just reaches each height (bisection).
"""

import math

PARAMS = {"L": 25.0, "h1": 20.0, "h2": 24.0}
ANSWER = 22.0
VARIANTS = [{"h1": 7.0}, {"L": 13.0, "h1": 5.0, "h2": 12.0}, {"L": 10.0, "h1": 6.0, "h2": 8.0}]
TOL = 1e-9


def solve(L=25.0, h1=20.0, h2=24.0):
    return math.sqrt(L * L - h1 * h1) + math.sqrt(L * L - h2 * h2)


def check(L=25.0, h1=20.0, h2=24.0):
    def foot(h):
        lo, hi = 0.0, L
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if mid * mid + h * h < L * L else (lo, mid)
        return (lo + hi) / 2

    return foot(h1) + foot(h2)
