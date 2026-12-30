"""ข้อ 29 — 0.4(p + 10) + 0.6(p + 20)/3 = p − 4 gives p = 30.

``check`` builds a school of 10 pupils; k is the 40 percent."""
from fractions import Fraction

PARAMS = {'k': 40}
ANSWER = 26
VARIANTS = [{'k': 25}]


def solve(k=40):
    f = Fraction(k, 100)
    c = 10 * f + (1 - f) * Fraction(20, 3) + 4
    return c / (1 - f - (1 - f) / 3) - 4


def check(k=40):
    for i in range(1, 2000):
        p = Fraction(i, 5)
        if (k * (p + 10) + (100 - k) * (p + 20) / 3) / 100 == p - 4:
            return p - 4
    return None

