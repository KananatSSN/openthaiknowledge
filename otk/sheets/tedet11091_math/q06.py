"""ข้อ 6 — 7, 8 and 9.

``check`` compares the denominators; n is the 47."""
from fractions import Fraction

PARAMS = {'n': 47}
ANSWER = 3
VARIANTS = [{'n': 84}]


def solve(n=47):
    return sum(Fraction(5, 11) < Fraction(5, d) < Fraction(5, 6) and Fraction(n, 10) < d + Fraction(4, 10) for d in range(1, 10))


def check(n=47):
    return len([d for d in range(1, 10) if 6 < d < 11 and n < 10 * d + 4])

