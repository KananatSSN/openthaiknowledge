"""ข้อ 20 — (y − 1)² = 8(x + 1): focus (1, 1), directrix x = −3, radius 4.

``check`` finds the focus and the directrix from points of the curve."""
from fractions import Fraction as F

PARAMS = {'k': 8, 'c': 7}
ANSWER = '-2, -2, -14'
VARIANTS = [{'k': 4, 'c': 3}, {'c': 15}]


def solve(k=8, c=7):
    # (y − 1)² = k(x + (c + 1)/k)
    h, p = F(-(c + 1), k), F(k, 4)
    r = 2 * p
    x = h + p
    return f'{-2 * x}, -2, {x * x + 1 - r * r}'


def check(k=8, c=7):
    pts = [(F((y - 1) ** 2 - c - 1, k), F(y)) for y in (1, 3, 5, 9)]
    for i in range(-80, 81):
        fx = F(i, 4)
        for j in range(-80, 81):
            d = F(j, 4)
            if d != fx and all((x - fx) ** 2 + (y - 1) ** 2 == (x - d) ** 2 for x, y in pts):
                return f'{-2 * fx}, -2, {fx * fx + 1 - (fx - d) ** 2}'
