"""ข้อ 7 — f(x) = x³/3 − k x (k = 4) on [a, b] = [−1, 3]: f′ = x² − k, critical x = 2 inside; f(−1) = 11/3, f(2) = −16/3, f(3) = −3:
ค่าสูงสุดสัมบูรณ์ 11/3 ที่ x = −1, ค่าต่ำสุดสัมบูรณ์ −16/3 ที่ x = 2.

The answer is ((max, at), (min, at)). ``check`` scans a fine grid and refines by golden-section search.
"""

import math

PARAMS = {"k": 4.0, "a": -1.0, "b": 3.0}
ANSWER = ((11 / 3, -1.0), (-16 / 3, 2.0))
VARIANTS = [{"k": 1.0}, {"b": 4.0}, {"k": 9.0, "a": -4.0}]
TOL = 1e-7


def _f(k, x):
    return x ** 3 / 3 - k * x


def solve(k=4.0, a=-1.0, b=3.0):
    cands = [a, b] + [x for x in (-math.sqrt(k), math.sqrt(k)) if a < x < b]
    hi = max(cands, key=lambda x: _f(k, x))
    lo = min(cands, key=lambda x: _f(k, x))
    return ((_f(k, hi), hi), (_f(k, lo), lo))


def check(k=4.0, a=-1.0, b=3.0):
    def refine(sign):
        xs = [a + (b - a) * i / 4000 for i in range(4001)]
        x0 = max(xs, key=lambda x: sign * _f(k, x))
        lo, hi = max(a, x0 - (b - a) / 4000), min(b, x0 + (b - a) / 4000)
        g = (math.sqrt(5) - 1) / 2
        for _ in range(100):
            m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
            lo, hi = (lo, m2) if sign * _f(k, m1) > sign * _f(k, m2) else (m1, hi)
        x = (lo + hi) / 2
        return (_f(k, x), round(x, 6))

    return (refine(1), refine(-1))
