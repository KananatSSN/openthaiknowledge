"""ข้อ 27 — R(x) = a(x² + x + 1) + 7x + 16 with R(1) = 3a + 23 = 8, so a = −5 and R(10) − R(−10) = 20 · 2 = 40.

``check`` finds R from the three conditions on its coefficients; r is the remainder 8."""
from fractions import Fraction

PARAMS = {'r': 8}
ANSWER = 40
VARIANTS = [{'r': 5}]


def solve(r=8):
    return 20 * ((r - 23) // 3 + 7)


def check(r=8):
    # R = ux² + vx + w: modulo x² + x + 1 it is (v − u)x + (w − u)
    for u in (Fraction(k, 3) for k in range(-300, 301)):
        v, w = 7 + u, 16 + u
        if u + v + w == r:
            return int((100 * u + 10 * v + w) - (100 * u - 10 * v + w))
    return None
