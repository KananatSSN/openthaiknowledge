"""ข้อ 6 — 1/15 + 1/30 = 1/10.

``check`` moves the robots; b is the 30 seconds."""
from fractions import Fraction

PARAMS = {'b': 30}
ANSWER = 10
VARIANTS = [{'b': 60}]


def solve(b=30):
    return 1 / (Fraction(1, 15) + Fraction(1, b))


def check(b=30):
    return next(Fraction(t, 10) for t in range(1, 10000) if Fraction(t, 150) + Fraction(t, 10 * b) >= 1)

