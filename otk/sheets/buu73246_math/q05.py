"""ข้อ 5 — Σ 1/(n ln(kn)) (k = 2): f(x) = 1/(x ln(kx)) is positive and decreasing, and ∫₁^R f = ln ln(kR) − ln ln k → ∞,
so ลู่ออก by the integral test. The answer is ("diverges", "integral").

``check`` integrates f numerically to 10³, 10⁶, 10¹² and sees the increments not shrink (``_conv``).
"""

import math

from ._conv import integral_growth

PARAMS = {"k": 2.0}
ANSWER = ("diverges", "integral")
VARIANTS = [{"k": 3.0}, {"k": 5.0}, {"k": 10.0}]


def solve(k=2.0):
    return ("diverges", "integral")


def check(k=2.0):
    first, second = integral_growth(lambda x: 1 / (x * math.log(k * x)))
    return ("diverges" if second > 0.5 * first else "converges", "integral")
