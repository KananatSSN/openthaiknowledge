"""ข้อ 19 — 25% of 300 is 75 apple fans (option 1).

The answer is the count. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` divides first."""

from fractions import Fraction

PARAMS = {'total': 300, 'p': 25}
ANSWER = 75
VARIANTS = [{'p': 15}, {'total': 400}, {'total': 120, 'p': 35}]
TOL = 1e-9
NOTE = 'The percentage is read from the pie chart.'


def solve(total=300, p=25):
    v = Fraction(total * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(total=300, p=25):
    return total / 100 * p
