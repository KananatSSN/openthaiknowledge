"""ข้อ 4 — 80 and 0.4.

``check`` counts the places between the digits; b is the second digit."""
from fractions import Fraction

PARAMS = {'b': 4}
ANSWER = 200
VARIANTS = [{'b': 2}]


def solve(b=4):
    return Fraction(80) / Fraction(b, 10)


def check(b=4):
    x = f'189.{b}02'
    far = x.index('.') - x.index('8')
    return 8 * 10 ** far // b

