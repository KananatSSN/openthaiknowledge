"""ข้อ 5 — two diameters meet at the centre: 2x + y = 5 and x + 3y = 10 give (1, 3), so r² = 5² + 1² = 26.

The answer is the radius. ``check`` solves the two lines by elimination in floats."""

import math
from fractions import Fraction

PARAMS = {'l1': (2, 1, 5), 'l2': (1, 3, 10), 'P': (6, 4)}
ANSWER = math.sqrt(26)
VARIANTS = [{'P': (0, 0)}, {'l1': (1, -1, 0)}, {'l2': (3, -2, 1), 'P': (5, -1)}]


def solve(l1=(2, 1, 5), l2=(1, 3, 10), P=(6, 4)):
    (a, b, c), (d, e, f) = l1, l2
    det = a * e - b * d
    x, y = Fraction(c * e - b * f, det), Fraction(a * f - c * d, det)
    return math.sqrt((P[0] - x) ** 2 + (P[1] - y) ** 2)


def check(l1=(2, 1, 5), l2=(1, 3, 10), P=(6, 4)):
    (a, b, c), (d, e, f) = l1, l2
    y = (f - d * c / a) / (e - d * b / a) if a else c / b
    x = (c - b * y) / a if a else (f - e * y) / d
    return math.dist(P, (x, y))
