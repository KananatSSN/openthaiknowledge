"""ข้อ 19 — (35 − 20)% of 300 = 45 rai more cabbage than kale (option 2).

The answer is the difference. The item asks for the way to compute it; the answer records its value. ``check`` takes each share first."""

from fractions import Fraction

PARAMS = {'T': 300, 'a': 35, 'b': 20}
ANSWER = 45
VARIANTS = [{'b': 12}, {'T': 500}, {'T': 240, 'a': 26, 'b': 12}]
TOL = 1e-9


def solve(T=300, a=35, b=20):
    v = Fraction(T * (a - b), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(T=300, a=35, b=20):
    return T * a / 100 - T * b / 100
