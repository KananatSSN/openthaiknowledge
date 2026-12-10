"""ข้อ 1.2 — A = −1, B = 1, C = 0, so ((−8)/2 + 0)/(3 + 1) = −1.

The answer is the value. ``check`` evaluates with floats."""

from fractions import Fraction

PARAMS = {'a': (5, 3, -2), 'b': (4, -5, 21), 'c': (-4, 2, 3, -4)}
ANSWER = -1
VARIANTS = [{'a': (5, 3, -1)}, {'b': (4, -5, 23)}, {'c': (-4, 2, 3, 0)}]


def solve(a=(5, 3, -2), b=(4, -5, 21), c=(-4, 2, 3, -4)):
    A = a[0] + a[1] * a[2]
    B = b[0] * b[1] + b[2]
    C = c[0] * (c[1] - c[2]) + c[3]
    v = (Fraction(8 * A * B, 2) + C * (-A)) / (3 * B - A)
    return int(v) if v.denominator == 1 else float(v)


def check(a=(5, 3, -2), b=(4, -5, 21), c=(-4, 2, 3, -4)):
    A = 5.0 + 0 * a[0] if False else a[0] + a[1] * a[2]
    B = b[0] * b[1] + b[2]
    C = c[0] * (c[1] - c[2]) + c[3]
    v = ((8 * A * B) / 2 + C * (-A)) / (3 * B - A)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
