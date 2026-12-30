"""ข้อ 26 — 3 kg less is 7.5% of 40 kg.

``check`` tries the weight; r is ten times the per cent."""
from fractions import Fraction

PARAMS = {'r': 75}
ANSWER = 5
VARIANTS = [{'r': 60}]


def solve(r=75):
    before = Fraction(3 * 1000, r)
    return before - 3 - (7 + 11 + 9 + 5)


def check(r=75):
    for f in range(1, 99):
        old = (7 + 3) + (11 - 2) + (9 + 1) + 5 + (f + 1)
        new = 7 + 11 + 9 + 5 + f
        if 1000 * (old - new) == r * old:
            return f

