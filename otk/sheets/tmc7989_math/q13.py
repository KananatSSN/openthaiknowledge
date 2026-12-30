"""ข้อ 13 — All quotients are r, so the big quotient is r³ = 8 and r = 2.

``check`` tries r with chosen y; e is the 8."""
from fractions import Fraction

PARAMS = {'e': 8}
ANSWER = 2
VARIANTS = [{'e': 27}]


def solve(e=8):
    return round(e ** (1 / 3))


def check(e=8):
    y = (Fraction(1, 7), Fraction(3), Fraction(-5, 2))
    low = sum(k * v ** 3 for k, v in zip((2, 3, 5), y))
    for r in range(-10, 11):
        if sum(k * (r * v) ** 3 for k, v in zip((2, 3, 5), y)) == e * low:
            return r

