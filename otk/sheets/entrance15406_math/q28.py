"""ข้อ 28 — The middle of BC is (4, 2), so the direction is (3, 2)/√13.

``check`` tests the options: length 1, and parallel to AB + AC."""
from math import hypot, sqrt

PARAMS = {'c': (3, 4)}
ANSWER = '3'
VARIANTS = [{'c': (1, 2)}, {'c': (-1, 4)}]
_O = ((2 / sqrt(5), 1 / sqrt(5)), (1 / sqrt(5), 2 / sqrt(5)), (3 / sqrt(13), 2 / sqrt(13)), (2 / sqrt(5), 3 / sqrt(5)))


def solve(c=(3, 4)):
    v = ((5 + c[0]) / 2 - 1, c[1] / 2)
    n = hypot(*v)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o[0] - v[0] / n) + abs(o[1] - v[1] / n) < 1e-9) or '5'


def check(c=(3, 4)):
    s = (4 + c[0] - 1, 0 + c[1])
    return ', '.join(str(i) for i, (x, y) in enumerate(_O, 1) if abs(x * x + y * y - 1) < 1e-9 and abs(x * s[1] - y * s[0]) < 1e-9 and x * s[0] + y * s[1] > 0) or '5'
