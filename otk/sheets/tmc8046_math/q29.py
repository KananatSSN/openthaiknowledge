"""ข้อ 29 — PQ is 2√2 from BC; with the radius r, 4² + (2√2 − r)² = (4 + r)² gives r = 2 − √2 and a + b = 4.

``check`` finds the radius by halving; bc is the 8."""
from math import hypot, sqrt

PARAMS = {'bc': 8}
ANSWER = 4
VARIANTS = [{'bc': 12}]


def solve(bc=8):
    # r = (bc/4) − √((bc/4)²/2)
    a = bc // 4
    b2 = a * a
    return a + b2 / 2 if b2 % 2 else a + b2 // 2


def check(bc=8):
    m = bc / 2
    height = m / sqrt(2)
    lo, hi = 0.0, height
    for _ in range(200):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if hypot(m, height - r) > m + r else (lo, r)
    a = bc // 4
    return round(a + (a - lo) ** 2, 9)

