"""ข้อ 13 — The heights of the two triangles add to BC = 10.

``check`` takes the areas from coordinates; a and b are AB = 8 and AC = 6."""
from fractions import Fraction
from math import hypot

PARAMS = {'a': 8, 'b': 6}
ANSWER = 50
VARIANTS = [{'a': 12, 'b': 16}]


def solve(a=8, b=6):
    return Fraction(a * a + b * b, 2)


def check(a=8, b=6):
    c = hypot(a, b)
    x = a * a / c
    y = a * b / c                                # B = (0, 0), C = (c, 0), A = (x, y)
    area = lambda p, q, r: abs((q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])) / 2
    return round(area((x, y), (0, 0), (0, -c)) + area((x, y), (c, 0), (c, -c)), 9)

