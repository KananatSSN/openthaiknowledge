"""ข้อ 25 — lim_{x→0⁺} xᵖ cos(1/x) (p = 1/2) = 0 by squeezing between ±xᵖ.

``check`` takes the largest |value| on a fine sample of a tiny interval.
"""

import math

PARAMS = {"p": 0.5}
ANSWER = 0.0
VARIANTS = [{"p": 1.0}, {"p": 2.0}, {"p": 1.5}]
TOL = 1e-6


def solve(p=0.5):
    return 0.0


def check(p=0.5):
    return round(max(abs(x ** p * math.cos(1 / x)) for x in (1e-30 * k for k in range(1, 2000))), 6)
