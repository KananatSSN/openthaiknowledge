"""ข้อ 11 — saving $10, $20, …, $110 over 11 days averages $60 (option 3).

The answer is the average of a, 2a, …, n·a. ``check`` adds the days up."""

from fractions import Fraction

PARAMS = {'a': 10, 'n': 11}
ANSWER = 60
VARIANTS = [{'n': 9}, {'a': 15}, {'a': 4, 'n': 13}]


def solve(a=10, n=11):
    v = Fraction(a * (n + 1), 2)
    return int(v) if v.denominator == 1 else float(v)


def check(a=10, n=11):
    v = Fraction(sum(a * k for k in range(1, n + 1)), n)
    return int(v) if v.denominator == 1 else float(v)
