"""ข้อ 1 — 1 1/5 = 1.2 is less than 1.5. The answer is the option number.

``check`` compares exact fractions; v is the decimal of option 2 in tenths."""
from fractions import Fraction

PARAMS = {'v': 15}
ANSWER = 2
VARIANTS = [{'v': 11}]


def solve(v=15):
    return 2 if 12 <= v else None


def check(v=15):
    pairs = ((Fraction(5, 8), Fraction(6, 10)), (Fraction(6, 5), Fraction(v, 10)), (Fraction(13, 5), Fraction(235, 100)), (Fraction(31, 8), Fraction(318, 100)))
    return next((k for k, (a, b) in enumerate(pairs, 1) if not a > b), None)

