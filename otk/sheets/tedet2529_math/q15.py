"""ข้อ 15 — 200 g for 1,500 cm², so 240 g for 1,800 cm².

``check`` uses the area that one ball covers; b is the 60 cm."""
from fractions import Fraction

PARAMS = {'b': 60}
ANSWER = 240
VARIANTS = [{'b': 30}]


def solve(b=60):
    return Fraction(5 * 40, 15 * 100) * Fraction(b * b, 2)


def check(b=60):
    one_ball = Fraction(15 * 100, 5)             # cm² for 40 g
    return Fraction(b * b, 2) / one_ball * 40

