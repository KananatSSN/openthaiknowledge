"""ข้อ 21 — The mean length is 20: 3 · (16 − 1) · 20.

``check`` adds thin strips; b is the 28."""
from fractions import Fraction
from math import pi, sqrt

PARAMS = {'b': 28}
ANSWER = 900
VARIANTS = [{'b': 24}]


def solve(b=28):
    return Fraction(3 * 15 * (12 + b), 2)


def check(b=28):
    n, total = 40000, 0.0
    for k in range(n):
        y = -4 + 8 * (k + 0.5) / n
        width = 2 * sqrt(16 - y * y) - (2 * sqrt(1 - y * y) if abs(y) < 1 else 0)
        total += width * (12 + (b - 12) * (4 - y) / 8) * 8 / n
    return round(total * 3 / pi, 2)

