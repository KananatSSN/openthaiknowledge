"""ข้อ 8 — y = x/(x² + 1) on [0, b] (b = 2): y′ = (1 − x²)/(x² + 1)², critical x = 1; y(0) = 0, y(1) = 1/2, y(2) = 2/5:
ค่าสูงสุดสมบูรณ์ 1/2 ที่ x = 1, ค่าต่ำสุดสมบูรณ์ 0 ที่ x = 0.

The answer is ((max, at), (min, at)). ``check`` scans a fine grid and refines by golden-section search.
"""

import math

PARAMS = {"b": 2.0}
ANSWER = ((0.5, 1.0), (0.0, 0.0))
VARIANTS = [{"b": 0.5}, {"b": 5.0}, {"b": 1.5}]
TOL = 1e-7


def _y(x):
    return x / (x * x + 1)


def solve(b=2.0):
    cands = [0.0, b] + ([1.0] if b > 1 else [])
    hi = max(cands, key=_y)
    lo = min(cands, key=_y)
    return ((_y(hi), hi), (_y(lo), lo))


def check(b=2.0):
    def best(sign):
        xs = [b * i / 4000 for i in range(4001)]
        x0 = max(xs, key=lambda x: sign * _y(x))
        lo, hi = max(0.0, x0 - b / 4000), min(b, x0 + b / 4000)
        g = (math.sqrt(5) - 1) / 2
        for _ in range(100):
            m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
            lo, hi = (lo, m2) if sign * _y(m1) > sign * _y(m2) else (m1, hi)
        x = (lo + hi) / 2
        return (_y(x), round(x, 6) + 0.0)

    return (best(1), best(-1))
