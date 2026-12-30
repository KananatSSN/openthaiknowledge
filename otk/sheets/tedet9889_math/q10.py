"""ข้อ 10 — 3a + 12b = 24 and 60a + 160b = 400 give a = 4 and b = 1 hundred grams.

``check`` tries the grams; e is the 400."""
from fractions import Fraction

PARAMS = {'e': 400}
ANSWER = 500
VARIANTS = [{'e': 360}]


def solve(e=400):
    b = Fraction(480 - e, 240 - 160)
    return 100 * (8 - 4 * b + b)


def check(e=400):
    return next(m + g for m in range(0, 2001, 5) for g in range(0, 2001, 5) if 3 * m + 12 * g == 2400 and 60 * m + 160 * g == 100 * e)

