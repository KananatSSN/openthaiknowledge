"""ข้อ 13 — 12 1/2 − 2 · 5 11/14. The answer is the option number.

``check`` fills the empty tank again."""
from fractions import Fraction

PARAMS = {'o': ['1/2', '4/7', '9/14', '6/7', '13/14']}
ANSWER = 5
VARIANTS = [{'o': ['4/7', '9/14', '6/7', '13/14', '1/2']}]


def solve(o=['1/2', '4/7', '9/14', '6/7', '13/14']):
    full, half = Fraction(25, 2), Fraction(47, 7)
    return [Fraction(x) for x in o].index(2 * half - full) + 1


def check(o=['1/2', '4/7', '9/14', '6/7', '13/14']):
    for k, x in enumerate(o, 1):
        tank = Fraction(x)
        if tank + (Fraction(25, 2) - tank) / 2 == Fraction(47, 7):
            return k

