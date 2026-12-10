"""ข้อ 22 — ที่ดินติดแม่น้ำสองด้าน รั้วสองด้านยาวรวม P = 4 km: x + y = P, A = x(P − x), A′ = 0 at x = P/2: 2 km by 2 km (A = 4 km²).

The answer is (width, length, area) = (2, 2, 4). ``check`` maximizes A by golden-section search.
"""

import math

PARAMS = {"p": 4.0}
ANSWER = (2.0, 2.0, 4.0)
VARIANTS = [{"p": 10.0}, {"p": 1.0}, {"p": 7.0}]
TOL = 1e-7


def solve(p=4.0):
    return (p / 2, p / 2, p * p / 4)


def check(p=4.0):
    lo, hi = 0.0, p
    g = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, m2) if m1 * (p - m1) > m2 * (p - m2) else (m1, hi)
    x = (lo + hi) / 2
    return (x, p - x, x * (p - x))
