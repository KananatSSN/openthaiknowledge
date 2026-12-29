"""ข้อ 21 — the slope 1 makes a = 4, and the radius from (0, 2) to (4, 5) is 5: y = 2 ± 5.

``check`` tries whole a and points of the Y axis."""
from fractions import Fraction as F

PARAMS = {'c': (2, 8), 'd': (-2, 4), 'k': 2}
ANSWER = '-3, 7'
VARIANTS = [{'k': 8}, {'k': 5}]


def solve(c=(2, 8), d=(-2, 4), k=2):
    a = 1 + F(3 * (c[0] - d[0]), c[1] - d[1])
    r = float(a * a + (5 - k) ** 2) ** 0.5
    return f'{k - r:g}, {k + r:g}'


def check(c=(2, 8), d=(-2, 4), k=2):
    a = next(a for a in range(-50, 51) if a != 1 and (5 - 2) * (c[0] - d[0]) == (c[1] - d[1]) * (a - 1))
    ys = [y / 4 for y in range(-400, 401) if (y / 4 - k) ** 2 == a * a + (5 - k) ** 2]
    return ', '.join(f'{y:g}' for y in ys)
