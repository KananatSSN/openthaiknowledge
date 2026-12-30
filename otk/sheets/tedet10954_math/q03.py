"""ข้อ 3 — Train and bridge are 340 m, bridge without train 110 m.

``check`` tries the length of the train; w is the whole length."""
from fractions import Fraction

PARAMS = {'w': 340}
ANSWER = 115
VARIANTS = [{'w': 360}]


def solve(w=340):
    return Fraction(w - 110, 2)


def check(w=340):
    return next(t for t in range(1, w) if (w - t) - t == 110)

