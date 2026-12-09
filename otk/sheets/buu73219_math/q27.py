"""ข้อ 27 — กล่องเปิดจากแผ่น a × b (8 × 15) ตัดมุมจัตุรัสด้าน x: V = x(a − 2x)(b − 2x), V′ = 12x² − 4(a + b)x + ab = 0;
the root in (0, a/2) is x = ((a + b) − √((a + b)² − 3ab))/6 = 5/3 cm.

The answer is 5/3. ``check`` maximizes V by golden-section search on (0, a/2).
"""

import math

PARAMS = {"a": 8.0, "b": 15.0}
ANSWER = 5 / 3
VARIANTS = [{"a": 10.0}, {"b": 8.0}, {"a": 12.0, "b": 20.0}]
TOL = 1e-7


def solve(a=8.0, b=15.0):
    return ((a + b) - math.sqrt((a + b) ** 2 - 3 * a * b)) / 6


def check(a=8.0, b=15.0):
    def v(x):
        return x * (a - 2 * x) * (b - 2 * x)

    lo, hi = 0.0, min(a, b) / 2
    g = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, m2) if v(m1) > v(m2) else (m1, hi)
    return (lo + hi) / 2
