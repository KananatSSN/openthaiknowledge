"""ข้อ 27 — 15,300 seconds.

``check`` compares the bills minute by minute; f is the free time in minutes."""
from fractions import Fraction

PARAMS = {'f': 60}
ANSWER = 255
VARIANTS = [{'f': 90}]


def solve(f=60):
    seconds = Fraction(180 - 99 + Fraction(2, 100) * 60 * f, Fraction(1, 100))
    return seconds / 60


def check(f=60):
    return next(m for m in range(f, 5000) if 18000 + 60 * m == 9900 + 120 * (m - f))

