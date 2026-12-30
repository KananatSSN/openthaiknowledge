"""ข้อ 9 — 4 degrees a minute.

``check`` warms the water step by step; t is the temperature at the start."""
from fractions import Fraction

PARAMS = {'t': 12}
ANSWER = 22
VARIANTS = [{'t': 20}]


def solve(t=12):
    return Fraction(100 - t, Fraction(52 - 12, 10))


def check(t=12):
    minutes = 0
    while t < 100:
        t += (20 - 12) // 2
        minutes += 1
    return minutes

