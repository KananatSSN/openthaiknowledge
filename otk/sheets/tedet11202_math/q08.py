"""ข้อ 8 — 1.5 · 28.

``check`` adds the gaps; n is the number of lines."""
from fractions import Fraction

PARAMS = {'n': 8}
ANSWER = 42
VARIANTS = [{'n': 9}]


def solve(n=8):
    return Fraction(3, 2) * (n - 1) * n / 2


def check(n=8):
    at = gap = 0
    for _ in range(n - 1):
        gap += 1.5
        at += gap
    return at

