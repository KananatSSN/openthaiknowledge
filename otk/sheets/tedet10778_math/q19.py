"""ข้อ 19 — 250 + 6x = 100 + 12(x − 10).

``check`` compares the bills minute by minute; b is the 250 baht."""
from fractions import Fraction

PARAMS = {'b': 250}
ANSWER = 45
VARIANTS = [{'b': 220}]


def solve(b=250):
    return Fraction(b - 100 + 120, 6)


def check(b=250):
    for x in range(1000):
        if 100 * b + 10 * 60 * x == 100 * 100 + 20 * 60 * max(0, x - 10):
            return x
    return None

