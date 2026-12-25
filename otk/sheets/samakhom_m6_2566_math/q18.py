"""ข้อ 18 — of the 14·14 cases 27 have a boy born on Friday, and 13 of these are two boys: 13/27.

``days`` is the 7. ``check`` lists the cases."""
from fractions import Fraction
from itertools import product

PARAMS = {'days': 7}
ANSWER = Fraction(13, 27)
VARIANTS = [{'days': 1}, {'days': 12}, {'days': 2}]


def solve(days):
    return Fraction(2 * days - 1, 4 * days - 1)


def check(days):
    child = list(product('BG', range(days)))
    cases = [(a, b) for a in child for b in child if ('B', 0) in (a, b)]
    return Fraction(sum(a[0] == b[0] == 'B' for a, b in cases), len(cases))
