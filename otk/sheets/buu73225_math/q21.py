"""ข้อ 21 — f = −3x⁴ + 8x³ − 6 on [−1, 1]: f′ = −12x³ + 24x² = 12x²(2 − x), critical x = 0 (and 2, outside); f(−1) = −17,
f(0) = −6, f(1) = −1: ค่าต่ำสุดสัมบูรณ์ −17 ที่ x = −1, ค่าสูงสุดสัมบูรณ์ −1 ที่ x = 1.

The answer is ((min, at), (max, at)). ``check`` scans a fine grid and refines by golden-section search.
"""

import math

PARAMS = {"c": -6.0, "b": 1.0}
ANSWER = ((-17.0, -1.0), (-1.0, 1.0))
VARIANTS = [{"c": 0.0}, {"b": 3.0}, {"b": 2.5, "c": 1.0}]
TOL = 1e-7


def _f(c, x):
    return -3 * x ** 4 + 8 * x ** 3 + c


def solve(c=-6.0, b=1.0):
    cands = [-1.0, b] + [x for x in (0.0, 2.0) if -1 < x < b]
    lo = min(cands, key=lambda x: _f(c, x))
    hi = max(cands, key=lambda x: _f(c, x))
    return ((_f(c, lo), lo), (_f(c, hi), hi))


def check(c=-6.0, b=1.0):
    def best(sign):
        xs = [-1 + (b + 1) * i / 4000 for i in range(4001)]
        x0 = max(xs, key=lambda x: sign * _f(c, x))
        lo, hi = max(-1.0, x0 - (b + 1) / 4000), min(b, x0 + (b + 1) / 4000)
        g = (math.sqrt(5) - 1) / 2
        for _ in range(100):
            m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
            lo, hi = (lo, m2) if sign * _f(c, m1) > sign * _f(c, m2) else (m1, hi)
        x = (lo + hi) / 2
        return (_f(c, x), round(x, 6))

    return (best(-1), best(1))
