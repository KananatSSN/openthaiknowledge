"""ข้อ 16 — 12 g of salt are 4% of 300 g.

``check`` adds water gram by gram; w is the 200 g."""
from fractions import Fraction

PARAMS = {'w': 200}
ANSWER = 100
VARIANTS = [{'w': 300}]


def solve(w=200):
    return Fraction(6 * w, 4) - w


def check(w=200):
    return next(k for k in range(5000) if 4 * (w + k) == 6 * w)

