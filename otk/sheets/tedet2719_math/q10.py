"""ข้อ 10 — 1/6 > 1/n > 1/20, so n is 7 to 19.

``check`` tries the denominators; p and r are the last denominators on the two sides."""
from fractions import Fraction

PARAMS = {'p': 3, 'r': 5}
ANSWER = 13
VARIANTS = [{'r': 6}]


def solve(p=3, r=5):
    return (r - 1) * r - (p - 1) * p - 1


def check(p=3, r=5):
    return sum(Fraction(1, p - 1) - Fraction(1, p) > Fraction(1, n) > Fraction(1, r - 1) - Fraction(1, r) for n in range(1, 500))

