"""ข้อ 5 — Times 12: 5 ≤ 2x − 5 ≤ 11, so 5 ≤ x ≤ 8: 4 whole numbers.

``check`` tries whole numbers."""
from fractions import Fraction
import math

PARAMS = {'lo': 5, 'hi': 11}
ANSWER = 4
VARIANTS = [{'hi': 20}, {'lo': -4}, {'lo': 0, 'hi': 7}]


def solve(lo=5, hi=11):
    # 3(2x + 1) − 4(x + 2) = 2x − 5
    return math.floor(Fraction(hi + 5, 2)) - math.ceil(Fraction(lo + 5, 2)) + 1


def check(lo=5, hi=11):
    return sum(Fraction(lo, 12) <= Fraction(2 * x + 1, 4) - Fraction(x + 2, 3) <= Fraction(hi, 12)
               for x in range(-200, 201))
