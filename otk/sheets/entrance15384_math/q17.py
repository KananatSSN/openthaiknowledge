"""ข้อ 17 — the sides are 2x and 2 · (2/3)√(9 − x²).

``check`` finds the top corner by halving and multiplies."""
from math import sqrt

PARAMS = {'b2': 4}                              # x²/9 + y²/b2 = 1
ANSWER = '3'
VARIANTS = [{'b2': 1}, {'b2': 16}]
_K = (2, 4, 8, 16)


def solve(b2=4):
    return ', '.join(str(i) for i, k in enumerate(_K, 1) if k == 4 * sqrt(b2)) or 'ไม่มี'


def check(b2=4):
    def corner(x):
        lo, hi = 0.0, 10.0
        for _ in range(100):
            y = (lo + hi) / 2
            lo, hi = (y, hi) if x * x / 9 + y * y / b2 < 1 else (lo, y)
        return lo
    return ', '.join(str(i) for i, k in enumerate(_K, 1)
                     if all(abs(2 * x * 2 * corner(x) - k * x * sqrt(9 - x * x) / 3) < 1e-9 for x in (0.5, 1, 2.5))) or 'ไม่มี'
