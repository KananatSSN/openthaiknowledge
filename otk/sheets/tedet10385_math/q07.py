"""ข้อ 7 — The cube root of 64 · 8² is 16.

``check`` evaluates the formula for both countries; p is the 128 million people of B."""
from fractions import Fraction

PARAMS = {'p': 128}
ANSWER = 16
VARIANTS = [{'p': 16}]


def solve(p=128):
    v = Fraction(p, 2) * 64
    return next(k for k in range(1, 100) if k ** 3 == v)


def check(p=128):
    S = lambda people, gdp: 0.125 * (people * gdp ** 2) ** (1 / 3)
    return round(S(p, 2400) / S(2, 300), 9)

