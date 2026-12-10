"""ข้อ 1 — หมุนพื้นที่ใต้ y = x³ − 4x² + 4x = x(x − 2)² (0 ≤ x ≤ 2) รอบแกน y: shells 2π∫₀²x·x(x − 2)²dx = 2π(32/5 − 16 + 32/3) = 32π/15.

The answer is 32π/15. ``solve`` integrates the polynomial exactly; ``check`` uses washers in y (the inverse branches found by
bisection) with Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 2.0}
ANSWER = 32 * math.pi / 15
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": 1.5}]
TOL = 1e-7


def solve(a=2.0):
    # x·x(x − a)² = x⁴ − 2a x³ + a² x², integrated on [0, a]
    return 2 * math.pi * (a ** 5 / 5 - 2 * a * a ** 4 / 4 + a * a * a ** 3 / 3)


def check(a=2.0):
    def f(x):
        return x * (x - a) ** 2

    peak = a / 3                                   # f′ = (x − a)(3x − a)
    top = f(peak)

    def branch(y, lo, hi, rising):
        for _ in range(100):
            mid = (lo + hi) / 2
            if (f(mid) < y) == rising:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    def washer(y):
        inner = branch(y, 0.0, peak, True)
        outer = branch(y, peak, a, False)
        return math.pi * (outer * outer - inner * inner)

    # y = top·sin²u: both ends behave like a square root (the outer branch at y = 0, the branches' meeting at the top)
    return gauss(lambda u: washer(top * math.sin(u) ** 2) * 2 * top * math.sin(u) * math.cos(u), 0.0, math.pi / 2, 96)
