"""ข้อ 11 — 19 kg and 35 kg.

``check`` tries the weights; e is the energy."""
from fractions import Fraction

PARAMS = {'e': 1995}
ANSWER = 54
VARIANTS = [{'e': 3990}]


def solve(e=1995):
    return Fraction(e, 105) + Fraction(e, 57)


def check(e=1995):
    return next(a for a in range(1, 999) if 105 * a == e) + next(b for b in range(1, 999) if 57 * b == e)

