"""ข้อ 11 — 4(x − 2)² + 3y² = 12 has foci (2, ±1), so y² = x/2.

``check`` finds the foci from the ends of the axes and tests the options."""
from math import sqrt

PARAMS = {'e': 4}                               # 4x² + 3y² − 16x + e = 0
ANSWER = '3'
VARIANTS = [{'e': -8}]
_O = (1, 4, 1 / 2, 1 / 8)                       # y² = kx


def solve(e=4):
    c2 = (16 - e) / 3 - (16 - e) / 4
    return ', '.join(str(i) for i, k in enumerate(_O, 1) if abs(2 * k - c2) < 1e-9)


def check(e=4):
    def end(dx, dy):
        lo, hi = 0.0, 50.0
        for _ in range(200):
            t = (lo + hi) / 2
            x, y = 2 + t * dx, t * dy
            lo, hi = (t, hi) if 4 * x * x + 3 * y * y - 16 * x + e < 0 else (lo, t)
        return lo
    y = sqrt(end(0, 1) ** 2 - end(1, 0) ** 2)
    return ', '.join(str(i) for i, k in enumerate(_O, 1) if abs(y * y - k * 2) < 1e-9)
