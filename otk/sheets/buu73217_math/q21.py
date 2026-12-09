"""ข้อ 21 — กล่องไม่มีฝา ก้นจัตุรัส พื้นที่ผิว S = 1200: x² + 4xh = S, V = x(S − x²)/4, V′ = (S − 3x²)/4 = 0 at
x = √(S/3) = 20, h = (S − x²)/(4x) = 10.

The answer is (side, height) = (20, 10). ``check`` maximizes V by golden-section search.
"""

import math

PARAMS = {"s": 1200.0}
ANSWER = (20.0, 10.0)
VARIANTS = [{"s": 300.0}, {"s": 48.0}, {"s": 2700.0}]
TOL = 1e-6


def solve(s=1200.0):
    x = math.sqrt(s / 3)
    return (x, (s - x * x) / (4 * x))


def check(s=1200.0):
    def v(x):
        return x * (s - x * x) / 4

    lo, hi = 0.0, math.sqrt(s)
    g = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, m2) if v(m1) > v(m2) else (m1, hi)
    x = (lo + hi) / 2
    return (x, (s - x * x) / (4 * x))
