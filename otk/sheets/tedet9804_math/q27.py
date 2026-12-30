"""ข้อ 27 — 27/64 − 343/1000 = 0.078875.

``check`` lets both balls bounce; d is the difference in eighths of a centimetre."""
from fractions import Fraction

PARAMS = {'d': 631}
ANSWER = 10
VARIANTS = [{'d': 1262}]


def solve(d=631):
    return Fraction(d, 8) / (Fraction(3, 4) ** 3 - Fraction(7, 10) ** 3) / 100


def check(d=631):
    for metres in range(1, 100):
        a = b = Fraction(100 * metres)
        for _ in range(3):
            a, b = a * 3 / 4, b * 7 / 10
        if 8 * (a - b) == d:
            return metres
    return None

