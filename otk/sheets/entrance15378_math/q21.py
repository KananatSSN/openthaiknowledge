"""ข้อ 21 — the focus is (0, 2) and C is a quarter of the way to B, (−1, 4); r² = 5.

``check`` finds C by its distances and tests points of the circle."""
from fractions import Fraction as F

PARAMS = {'b': (-4, 10), 'ratio': 3}
ANSWER = '2, -8, 12'
VARIANTS = [{'b': (4, 10)}, {'ratio': 1}]


def solve(b=(-4, 10), ratio=3):
    c = F(b[0], ratio + 1), 2 + F(b[1] - 2, ratio + 1)
    r2 = c[0] ** 2 + (c[1] - 2) ** 2
    return f'{-2 * c[0]}, {-2 * c[1]}, {c[0] ** 2 + c[1] ** 2 - r2}'


def check(b=(-4, 10), ratio=3):
    a = (0, 2)
    c = next((x, y) for x in (F(i, 4) for i in range(-80, 81)) for y in (F(j, 4) for j in range(-80, 81))
             if all(ratio * (p - q) == t - p for p, q, t in zip((x, y), a, b)))
    d, e = -2 * c[0], -2 * c[1]
    return f'{d}, {e}, {-(a[0] ** 2 + a[1] ** 2 + d * a[0] + e * a[1])}'
