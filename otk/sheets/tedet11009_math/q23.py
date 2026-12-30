"""ข้อ 23 — 300/n lies between 10 and 150 for n = 3 to 29.

``check`` cuts into n pieces and collects the lengths; m is the 10 cm."""
from fractions import Fraction

PARAMS = {'m': 10}
ANSWER = 27
VARIANTS = [{'m': 20}]


def solve(m=10):
    return (300 - 1) // m - 2


def check(m=10):
    return len({Fraction(100, n) + Fraction(200, n) for n in range(1, 500) if m < Fraction(300, n) < 150})

