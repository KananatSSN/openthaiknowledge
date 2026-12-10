"""ข้อ 22 — mangosteen 20% and durian 25% of 40 students differ by 2.

The answer is the difference for total and percentages a, b. ``check`` takes each share first."""

from fractions import Fraction

PARAMS = {'total': 40, 'a': 25, 'b': 20}
ANSWER = 2
VARIANTS = [{'total': 80}, {'a': 30}, {'total': 60, 'a': 35, 'b': 10}]
TOL = 1e-9
NOTE = 'The percentages are read from the pie chart.'


def solve(total=40, a=25, b=20):
    v = Fraction(total * (a - b), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(total=40, a=25, b=20):
    return total * a / 100 - total * b / 100
