"""ข้อ 2 — A = 89/28, B = 5/28, C = 21/28: the largest minus the smallest is 84/28 = 3.

The answer is the difference. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': (2, 3, 4, 3, 7), 'b': (6, 8, 4, 7), 'c': (7, 21, 8, 18)}
ANSWER = 3
VARIANTS = [{'a': (3, 1, 4, 3, 7)}, {'b': (7, 8, 1, 7)}, {'c': (7, 21, 2, 9)}]


def solve(a=(2, 3, 4, 3, 7), b=(6, 8, 4, 7), c=(7, 21, 8, 18)):
    A = a[0] + Fraction(a[1], a[2]) + Fraction(a[3], a[4])
    B = Fraction(b[0], b[1]) - Fraction(b[2], b[3])
    C = Fraction(c[0], c[1]) / Fraction(c[2], c[3])
    v = max(A, B, C) - min(A, B, C)
    return int(v) if v.denominator == 1 else float(v)


def check(a=(2, 3, 4, 3, 7), b=(6, 8, 4, 7), c=(7, 21, 8, 18)):
    A = a[0] + a[1] / a[2] + a[3] / a[4]
    B = b[0] / b[1] - b[2] / b[3]
    C = (c[0] / c[1]) / (c[2] / c[3])
    v = max(A, B, C) - min(A, B, C)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else round(v, 12)
