"""ข้อ 27 — b = 2 with 6 to 9 and b = 3 with 8 and 9.

``check`` multiplies out; m is the greatest number."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'m': 9}
ANSWER = 6
VARIANTS = [{'m': 10}]


def solve(m=9):
    return sum(Fraction(a, b) + Fraction(b, a) > 3 for a in range(2, m + 1) for b in range(2, a))


def check(m=9):
    return sum(a * a + b * b > 3 * a * b for a, b in combinations(range(2, m + 1), 2))

