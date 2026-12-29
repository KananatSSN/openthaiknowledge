"""ข้อ 57 — b − a = 4ab, so the fraction is −12ab/(3ab) = −4 and its size is 4, in (3, 4].

1/a − 1/b = k; the answer is the absolute value. ``check`` picks a and finds b."""
from fractions import Fraction

PARAMS = {'k': 4}
ANSWER = 4
VARIANTS = [{'k': 5}, {'k': 2}, {'k': 9}]


def solve(k=4):
    return abs(Fraction(-3 * k, 7 - k))


def check(k=4):
    a = Fraction(1, 11)
    b = 1 / (1 / a - k)
    return abs((3 * a - 3 * b) / (a + 7 * a * b - b))
