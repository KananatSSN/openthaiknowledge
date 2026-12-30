"""ข้อ 3 — 4 of 20 parts of 30 kg.

``check`` tries the weight of one part; w is the 30 kg."""
from fractions import Fraction

PARAMS = {'w': 30}
ANSWER = 6
VARIANTS = [{'w': 40}]


def solve(w=30):
    return Fraction(4 * w, 9 + 7 + 4)


def check(w=30):
    return next(4 * k / 2 for k in range(1, 100) if 9 * k + 7 * k + 4 * k == 2 * w)

