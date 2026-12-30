"""ข้อ 20 — Every meeting is four places further.

``check`` lets both run in small steps; k is the third meeting."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = 1
VARIANTS = [{'k': 2}]


def solve(k=3):
    return 4 * k % 12 + 1


def check(k=3):
    # Jane does 1 place while Tom does 2
    jane = tom = Fraction(0)
    met = 0
    while met < k:
        jane += Fraction(1, 4)
        tom -= Fraction(2, 4)
        met += (jane - tom) % 12 == 0
    return jane % 12 + 1

