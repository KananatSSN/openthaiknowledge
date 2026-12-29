"""ข้อ 40 — 12 + 5 − 2 = 15 of the 25 numbers are divisible by 2 or 5: 0.6.

``check`` lists the numbers."""
from fractions import Fraction

PARAMS = {'n': 25, 'a': 2, 'b': 5}
ANSWER = 0.6
VARIANTS = [{'n': 40}, {'b': 3}, {'n': 50, 'a': 3, 'b': 7}]


def solve(n=25, a=2, b=5):
    return Fraction(n // a + n // b - n // (a * b), n)


def check(n=25, a=2, b=5):
    return Fraction(len([k for k in range(1, n + 1) if not k % a or not k % b]), n)
