"""ข้อ 19 — 150 − 5 · 3.8.

``check`` joins strip by strip; n is the number of strips."""
from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 131
VARIANTS = [{'n': 11}]


def solve(n=6):
    return n * 25 - (n - 1) * Fraction(76, 20)


def check(n=6):
    fifths = 125
    for _ in range(n - 1):
        fifths += 125 - 19
    return fifths / 5

