"""ข้อ 17 — 46/45 · b/a = 4/81 gives b/a = 10/207.

``check`` tries the denominators; r is the digit 2 of the right side."""
from fractions import Fraction

PARAMS = {'r': 2}
ANSWER = 197
VARIANTS = [{'r': 1}]


def solve(r=2):
    x = Fraction(r, 9) ** 2 / Fraction(92, 90)
    return x.denominator - x.numerator


def check(r=2):
    for a in range(1, 2000):
        b = round(a * (r / 9) ** 2 / (1 + 2 / 90))
        if b and 46 * b * 81 == 45 * a * r * r:
            return a - b
    return None

