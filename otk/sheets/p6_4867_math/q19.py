"""ข้อ 19 — durian 40% and mango 20% of 2500 trees differ by 500 (option 2).

The answer is the difference for total and percentages a, b. ``check`` takes each share first."""

from fractions import Fraction

PARAMS = {'total': 2500, 'a': 40, 'b': 20}
ANSWER = 500
VARIANTS = [{'total': 3000}, {'a': 30, 'b': 10}, {'total': 800, 'a': 45, 'b': 15}]
TOL = 1e-9
NOTE = 'The percentages are read from the pie chart.'


def solve(total=2500, a=40, b=20):
    v = Fraction(total * (a - b), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(total=2500, a=40, b=20):
    return total * a / 100 - total * b / 100
