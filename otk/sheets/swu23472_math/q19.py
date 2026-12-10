"""ข้อ 19 — with x one-baht coins: 2x − 10 twos and x − 8 fives make 10x − 60 = 160, so x = 22 and there are 34 twos, 12 more.

The answer is twos − ones. ``check`` tries x."""

from fractions import Fraction

PARAMS = {'total': 160, 'less2': 10, 'less5': 8}
ANSWER = 12
VARIANTS = [{'total': 200}, {'less2': 5}, {'less5': 2, 'total': 190}]


def solve(total=160, less2=10, less5=8):
    x = Fraction(total + 2 * less2 + 5 * less5, 10)
    v = (2 * x - less2) - x
    return int(v) if v.denominator == 1 else float(v)


def check(total=160, less2=10, less5=8):
    return next(((2 * x - less2) - x for x in range(1, 10 ** 4) if x + 2 * (2 * x - less2) + 5 * (x - less5) == total), None)
