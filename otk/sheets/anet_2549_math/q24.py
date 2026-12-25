"""ข้อ 24 — the standard marks add to 0, so the last is −2.5: 60,000 − 25,000 = 35,000.

2.5 is ``s``. ``check`` tries salaries and adds the distances from the mean."""
from fractions import Fraction

PARAMS = {'s': Fraction(5, 2)}
ANSWER = 35000
VARIANTS = [{'s': 1}, {'s': -2}, {'s': Fraction(-1, 2)}]


def solve(s):
    return 60000 - 10000 * s


def check(s):
    others = 19 * 60000 + 10000 * s                       # the total of the 19 salaries
    return next(x for x in range(0, 200001, 500) if others + x == 20 * 60000)
