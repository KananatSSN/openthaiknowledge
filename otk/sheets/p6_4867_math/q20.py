"""ข้อ 20 — durian 65% and pomelo 25% of 5000 differ by 2000 (option 2).

The answer is the difference for total and percentages a, b. ``check`` takes each share first."""

from fractions import Fraction

PARAMS = {'total': 5000, 'a': 65, 'b': 25}
ANSWER = 2000
VARIANTS = [{'total': 4000}, {'a': 55}, {'total': 1200, 'a': 50, 'b': 15}]
TOL = 1e-9
NOTE = 'The percentages are read from the pie chart.'


def solve(total=5000, a=65, b=25):
    v = Fraction(total * (a - b), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(total=5000, a=65, b=25):
    return total * a / 100 - total * b / 100
