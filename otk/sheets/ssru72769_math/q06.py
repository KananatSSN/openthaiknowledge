"""ข้อ 4.3 — f(x) = x + eˣ: f(ln 2) = 2 + ln 2 and f′(ln 2) = 1 + 2 = 3, so (f⁻¹)′(2 + ln 2) = 1/3.

The answer is (f⁻¹)′(y) at y = 2 + ln 2. ``solve`` solves f(x) = y by Newton's method and returns 1/f′(x); ``check`` inverts f by
bisection and differentiates the inverse by a central difference.
"""

import math

PARAMS = {"y": 2 + math.log(2)}
ANSWER = 1 / 3
VARIANTS = [{"y": 1.0}, {"y": 0.0}, {"y": 5.0}]
TOL = 1e-6


def _f(x):
    return x + math.exp(x)


def solve(y=2 + math.log(2)):
    x = 0.0
    for _ in range(100):
        x -= (_f(x) - y) / (1 + math.exp(x))
    return 1 / (1 + math.exp(x))


def check(y=2 + math.log(2)):
    def inv(v):
        lo, hi = -50.0, 50.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if _f(mid) < v else (lo, mid)
        return (lo + hi) / 2

    h = 1e-5
    return (inv(y + h) - inv(y - h)) / (2 * h)
