"""ข้อ 8 — P(x) = 3x² − 72x + 576 on 0 ≤ x ≤ L (L = 15): P′ = 6x − 72 = 0 at x = 12 inside [0, L]: มลพิษต่ำสุดที่ x = 12 km.

The answer is 12. ``check`` minimizes P by golden-section search on [0, L].
"""

import math

PARAMS = {"a": 3.0, "b": -72.0, "L": 15.0}
ANSWER = 12.0
VARIANTS = [{"L": 10.0}, {"b": -60.0}, {"a": 2.0, "b": -40.0}]
TOL = 1e-7


def solve(a=3.0, b=-72.0, L=15.0):
    return min(max(-b / (2 * a), 0.0), L)


def check(a=3.0, b=-72.0, L=15.0):
    def p(x):
        return a * x * x + b * x + 576

    lo, hi = 0.0, L
    g = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, m2) if p(m1) < p(m2) else (m1, hi)
    return (lo + hi) / 2
