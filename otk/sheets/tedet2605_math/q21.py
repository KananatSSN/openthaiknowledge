"""ข้อ 21 — (x − 6)(y − 6) = 36 has nine solutions.

``check`` searches x; k is the 6."""
from fractions import Fraction

PARAMS = {'k': 6}
ANSWER = 9
VARIANTS = [{'k': 4}]


def solve(k=6):
    return sum(k * k % d == 0 for d in range(1, k * k + 1))


def check(k=6):
    return sum((Fraction(1, k) - Fraction(1, x)).numerator == 1 for x in range(k + 1, k * k + k + 1))

