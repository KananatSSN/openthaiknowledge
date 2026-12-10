"""ข้อ 10 — ช่วงการลู่เข้าของ Σ n(x − c)ⁿ/b^{n+1} (c = 5, b = 3): the ratio test gives |x − c| < b, and at x = c ± b the
terms are ±n(±1)ⁿ/b, which do not tend to 0: both ends diverge. The interval is (2, 8).

The answer is (left, right, left included, right included) = (2, 8, False, False). ``check`` takes the radius from the
ratio of coefficients far out and tests the endpoint terms numerically.
"""

import math

from ._conv import far, ratio

PARAMS = {"c": 5.0, "b": 3.0}
ANSWER = (2.0, 8.0, False, False)
VARIANTS = [{"c": 0.0}, {"b": 1.0}, {"c": -2.0, "b": 0.5}]
TOL = 1e-6


def solve(c=5.0, b=3.0):
    return (c - b, c + b, False, False)


def check(c=5.0, b=3.0):
    radius = 1 / ratio(lambda n: math.log(n) - (n + 1) * math.log(b))

    def end_ok(x):
        return abs(far(lambda n: n * ((x - c) / b) ** n / b, 10 ** 4)) < 1e-6

    return (c - radius, c + radius, end_ok(c - radius), end_ok(c + radius))
