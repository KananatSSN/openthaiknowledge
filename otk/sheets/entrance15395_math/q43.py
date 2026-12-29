"""ข้อ 43 — With u = 2ˣ: 4u⁴ + 11u² − 3 = 0, u² = 1/4, x = −1 and y = 25·4.

``check`` bisects the printed equation."""
from math import log2, sqrt

PARAMS = {'c': 3}
ANSWER = 100
VARIANTS = [{'c': 15}]


def solve(c=3):
    return 25 * (3 - log2((-11 + sqrt(121 + 16 * c)) / 8) / 2)


def check(c=3):
    lo, hi = -8.0, 8.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 6 * 2 ** (5 * x) + 11 * 2 ** (3 * x) - c * 2 ** x < 2 ** (5 * x + 1) else (lo, x)
    return 25 * (3 - lo)
