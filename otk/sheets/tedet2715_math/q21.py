"""ข้อ 21 — 2000 ÷ 64 = 31.25, while 2000 ÷ 32 = 62.5.

``check`` halves the load; w is the load."""
from fractions import Fraction

PARAMS = {'w': 2000}
ANSWER = 6
VARIANTS = [{'w': 900}]


def solve(w=2000):
    return next(n for n in range(30) if 60 * 2 ** n >= w)


def check(w=2000):
    load, n = Fraction(w), 0
    while load > 60:
        load /= 2
        n += 1
    return n

