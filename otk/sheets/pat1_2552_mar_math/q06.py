"""ข้อ 6 — the roots are 1, 2 and ½, with the sum 3.5.

``c`` are the coefficients. A double root counts once. ``check`` tests twelfths."""
from fractions import Fraction
from math import sqrt

PARAMS = {'c': (2, -7, 7, -2)}
ANSWER = Fraction(7, 2)
VARIANTS = [{'c': (1, -6, 11, -6)}, {'c': (1, -4, 5, -2)}, {'c': (2, -3, -3, 2)}]


def solve(c):
    p, q, r, s = c
    x = next(x for x in (1, -1, 2, -2) if ((p * x + q) * x + r) * x + s == 0)
    b = q + p * x
    d = sqrt(b * b - 4 * p * (r + b * x))
    return sum({float(x), (-b + d) / (2 * p), (-b - d) / (2 * p)})


def check(c):
    X = [Fraction(k, 12) for k in range(-120, 121)]
    return sum(x for x in X if c[0] * x ** 3 + c[1] * x * x + c[2] * x + c[3] == 0)
