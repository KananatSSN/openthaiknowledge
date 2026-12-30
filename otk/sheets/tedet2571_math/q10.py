"""ข้อ 10 — 0.2 · 0.7 + 0.8 · 0.3.

``check`` counts places on a grid of 10 by 10; b is tomorrow's 30 percent."""
from fractions import Fraction

PARAMS = {'b': 30}
ANSWER = 38
VARIANTS = [{'b': 40}]


def solve(b=30):
    return Fraction(20 * (100 - b) + 80 * b, 100)


def check(b=30):
    return sum((x < 2) != (10 * y < b) for x in range(10) for y in range(10))

