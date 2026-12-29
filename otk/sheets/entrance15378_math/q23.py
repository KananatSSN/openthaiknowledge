"""ข้อ 23 — the foci are (±2, 0) and 2a = 8, so b² = 12 and 3x² + 4y² = 48.

``check`` tests the four equations with points whose distances add to 8."""
from math import hypot, sqrt

PARAMS = {'total': 8, 'k': 3}
ANSWER = '3, 4, 48'
VARIANTS = [{'total': 6}, {'k': 12}]


def _show(a2, b2):
    k = next(k for k in range(200, 0, -1) if a2 % k == 0 and b2 % k == 0)
    return f'{b2 // k}, {a2 // k}, {a2 * b2 // k}'


def solve(total=8, k=3):
    c2 = k // 3 + k                     # x²/(k/3) − y²/k = 1
    a2 = total * total // 4
    return _show(a2, a2 - c2)


def check(total=8, k=3):
    a = sqrt(k / 3)                     # vertex; the asymptotes y = ±√3x give the focus at 2a
    c = 2 * a
    lo, hi = 0.0, 100.0
    for _ in range(100):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if 2 * hypot(c, y) < total else (lo, y)
    lo2, hi2 = c, 100.0
    for _ in range(100):
        x = (lo2 + hi2) / 2
        lo2, hi2 = (x, hi2) if (x - c) + (x + c) < total else (lo2, x)
    return _show(round(lo2 ** 2), round(lo ** 2))
