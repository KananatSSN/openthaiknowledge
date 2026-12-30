"""ข้อ 9 — 9 · 5 + 32.

``check`` goes up from the freezing point; c is the 25 °C."""
from fractions import Fraction

PARAMS = {'c': 25}
ANSWER = 77
VARIANTS = [{'c': 35}]


def solve(c=25):
    return Fraction(9 * c, 5) + 32


def check(c=25):
    return 32 + Fraction(212 - 32, 100) * c

