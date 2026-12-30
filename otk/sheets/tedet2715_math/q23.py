"""ข้อ 23 — 200 ÷ 4 · 5 = 250, and twice that.

``check`` tries the amount; w is the water at the end."""
from fractions import Fraction

PARAMS = {'w': 200}
ANSWER = 500
VARIANTS = [{'w': 240}]


def solve(w=200):
    return w * 5 // 4 * 2


def check(w=200):
    return next(x for x in range(1, 5000) if Fraction(x) / 2 * 4 / 5 == w)

