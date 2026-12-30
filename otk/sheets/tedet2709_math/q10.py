"""ข้อ 10 — 1.6, 1.28, 1.024, 0.8192 metres.

``check`` works with whole numbers; h is the first height in metres."""
from fractions import Fraction

PARAMS = {'h': 2}
ANSWER = 4
VARIANTS = [{'h': 3}]


def solve(h=2):
    n = 0
    x = Fraction(h)
    while x >= 1:
        x *= Fraction(4, 5)
        n += 1
    return n


def check(h=2):
    return next(n for n in range(1, 99) if h * 4 ** n < 5 ** n)

