"""ข้อ 21 — With u = 2ˣ: 4u⁴ + 11u² − 3 = 0, u² = 1/4, x = −1.

``check`` bisects the printed equation."""
from math import log2, sqrt

PARAMS = {'c': 3}
ANSWER = '1'
VARIANTS = [{'c': 15}]


def _pick(x):
    x = round(x, 9)
    t = (-2 <= x <= -0.75, -0.75 < x <= 0, 0 <= x <= 0.875, 0.875 < x <= 1.5)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)


def solve(c=3):
    return _pick(log2((-11 + sqrt(121 + 16 * c)) / 8) / 2)


def check(c=3):
    lo, hi = -8.0, 8.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 6 * 2 ** (5 * x) + 11 * 2 ** (3 * x) - c * 2 ** x < 2 ** (5 * x + 1) else (lo, x)
    return _pick(lo)
