"""ข้อ 7 — lim_{x→∞} sin(1 − cos x)/xᵖ (p = 1) = 0: the numerator is bounded by 1.

``check`` takes the largest |value| over a long stretch far out.
"""

import math

PARAMS = {"p": 1.0}
ANSWER = 0.0
VARIANTS = [{"p": 0.5}, {"p": 2.0}, {"p": 1.5}]
TOL = 1e-6


def solve(p=1.0):
    return 0.0


def check(p=1.0):
    big = 1e14
    return round(max(abs(math.sin(1 - math.cos(x)) / x ** p) for x in (big + 0.37 * k for k in range(200))), 6)
