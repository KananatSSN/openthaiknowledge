"""ข้อ 1 — √90 and 1 + √3 are irrational.

``check`` compares each number with fractions of small denominator; c is the 90."""
from math import isqrt, sqrt

PARAMS = {'c': 90}
ANSWER = 2
VARIANTS = [{'c': 81}]


def solve(c=90):
    return sum(isqrt(k) ** 2 != k for k in (49, 4, c, 3, 9 * 25))


def check(c=90):
    v = (-sqrt(49), 3 - sqrt(4), sqrt(c), 1 + sqrt(3), -sqrt(9 / 25))
    return sum(all(abs(x * d - round(x * d)) > 1e-9 for d in range(1, 200)) for x in v)

