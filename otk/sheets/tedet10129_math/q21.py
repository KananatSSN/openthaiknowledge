"""ข้อ 21 — 25, 34 and 33.

``check`` tries the number of the smaller village; k is the number in Tawan Chai village."""
from fractions import Fraction

PARAMS = {'k': 41}
ANSWER = 92
VARIANTS = [{'k': 44}]


def solve(k=41):
    s = Fraction(150 - 25 - 33 - k, 3)
    return 25 + 33 + 2 * s


def check(k=41):
    for s in range(150):
        if 25 + 2 * s + 33 + s + k == 150:
            return 150 - s - k
    return None

