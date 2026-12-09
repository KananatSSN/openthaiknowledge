"""ข้อ 4 — ค่าสูงสุด/ต่ำสุดสัมบูรณ์ของ f = x³ − k x + 1 บน [0, b] (k = 12, b = 3): f′ = 0 at x = √(k/3) = 2; compare
f(0) = 1, f(2) = −15, f(3) = −8: max 1 at x = 0, min −15 at x = 2.

The answer is ((max, at), (min, at)). ``check`` scans 3001 points and refines the best by golden-section search.
"""

import math

PARAMS = {"k": 12.0, "b": 3.0}
ANSWER = ((1.0, 0.0), (-15.0, 2.0))
VARIANTS = [{"b": 5.0}, {"k": 3.0}, {"k": 27.0, "b": 4.0}]
TOL = 1e-6


def _f(k, x):
    return x ** 3 - k * x + 1


def solve(k=12.0, b=3.0):
    xs = [0.0, b] + ([math.sqrt(k / 3)] if 0 < math.sqrt(k / 3) < b else [])
    hi = max(xs, key=lambda x: _f(k, x))
    lo = min(xs, key=lambda x: _f(k, x))
    return ((_f(k, hi), hi), (_f(k, lo), lo))


def check(k=12.0, b=3.0):
    grid = [b * j / 3000 for j in range(3001)]

    def refine(sign):
        x0 = max(grid, key=lambda x: sign * _f(k, x))
        lo, hi = max(0.0, x0 - b / 3000), min(b, x0 + b / 3000)
        g = (math.sqrt(5) - 1) / 2
        for _ in range(80):
            m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
            lo, hi = (lo, m2) if sign * _f(k, m1) > sign * _f(k, m2) else (m1, hi)
        x = (lo + hi) / 2
        return (_f(k, x), x)

    return (refine(1.0), refine(-1.0))
