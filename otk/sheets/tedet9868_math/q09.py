"""ข้อ 9 — 319 ÷ 3.19.

``check`` tries it with a number; p is the number of decimal places."""
from fractions import Fraction

PARAMS = {'p': 2}
ANSWER = 100
VARIANTS = [{'p': 1}]


def solve(p=2):
    return 319 / (Fraction(319) / 10 ** p)


def check(p=2):
    x = 7
    right, wrong = 319 * x * 10 ** p, 319 * x
    return right // wrong

