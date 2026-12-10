"""ข้อ 20 — (50 − 15)% of 300 is 105 more watermelon fans than rambutan fans (option 2).

The answer is the difference. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` takes each share first."""

from fractions import Fraction

PARAMS = {'total': 300, 'a': 50, 'b': 15}
ANSWER = 105
VARIANTS = [{'b': 25}, {'total': 400}, {'total': 120, 'a': 45, 'b': 20}]
TOL = 1e-9
NOTE = 'The percentages are read from the pie chart.'


def solve(total=300, a=50, b=15):
    v = Fraction(total * (a - b), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(total=300, a=50, b=15):
    return total * a / 100 - total * b / 100
