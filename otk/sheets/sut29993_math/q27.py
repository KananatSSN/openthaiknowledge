"""ข้อ 27 — เส้นแนวฉากของ f(x) = (m x + 1)/√(cos x) ที่ (0, 1) (m = 4): f′(0) = m, normal slope −1/m.

y = 1 − x/4; the answer is (slope, intercept) = (−1/4, 1). ``check``: central difference for f′(0).
"""

import math

PARAMS = {"m": 4.0}
ANSWER = (-0.25, 1.0)
VARIANTS = [{"m": 2.0}, {"m": -1.0}, {"m": 0.5}]
TOL = 1e-7


def solve(m=4.0):
    return (-1 / m, 1.0)


def check(m=4.0):
    def f(x):
        return (m * x + 1) / math.sqrt(math.cos(x))

    h = 1e-5
    slope = (f(h) - f(-h)) / (2 * h)
    return (-1 / slope, f(0.0))
