"""ข้อ 1 — (7 × 7) − 7 + (7 ÷ 7) = 49 − 7 + 1 = 43.

The answer is the value. ``check`` evaluates the expression with exact fractions."""

from fractions import Fraction

PARAMS = {'n': 7}
ANSWER = 43
VARIANTS = [{'n': 5}, {'n': 9}, {'n': 12}]


def solve(n=7):
    return n * n - n + 1


def check(n=7):
    v = Fraction(n) * n - n + Fraction(n, n)
    return int(v)
