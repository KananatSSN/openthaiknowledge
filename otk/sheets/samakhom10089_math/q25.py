"""ข้อ 25 — tan(2 arcsin x − π/2) = 1/(2x) gives √(1 − x²) = 2x² − 1, so x² = 3/4; only x = √3/2 fits.

``check`` scans (−1, 1) for sign changes of the printed equation; k is the factor in 1/(kx)."""
from math import acos, asin, atan, sqrt

PARAMS = {'k': 2}
ANSWER = 3 ** 0.5 / 2
VARIANTS = [{'k': 4}]


def solve(k=2):
    # 2x√(1 − x²) = kx(2x² − 1): with u = x², 4(1 − u) = k²(2u − 1)²
    a, b, c = 4 * k * k, 4 - 4 * k * k, k * k - 4
    u = (-b + sqrt(b * b - 4 * a * c)) / (2 * a)
    assert 2 * u - 1 > 0
    return sqrt(u)


def check(k=2):
    def gap(x):
        return atan(1 / (k * x)) - asin(x) + acos(x)
    total = 0
    for side in (-1, 1):
        xs = [side * (i + 0.5) / 1000 for i in range(1000)]
        for lo, hi in zip(xs, xs[1:]):
            if gap(lo) * gap(hi) < 0:
                up = gap(hi) > 0
                for _ in range(60):
                    x = (lo + hi) / 2
                    lo, hi = (x, hi) if (gap(x) < 0) == up else (lo, x)
                total += lo
    return total
