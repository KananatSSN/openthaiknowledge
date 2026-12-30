"""ข้อ 16 — 5, 6 and 7.

``check`` solves the inequality 3.15 ≤ q < 3.25; r is the rounded quotient in tenths."""
from fractions import Fraction
from math import floor

PARAMS = {'r': 32}
ANSWER = 18
VARIANTS = [{'r': 31}]


def solve(r=32):
    return sum(d for d in range(10) if floor(Fraction(709 + 10 * d, 240) * 10 + Fraction(1, 2)) == r)


def check(r=32):
    return sum(d for d in range(10) if 24 * (10 * r - 5) <= 10 * (709 + 10 * d) < 24 * (10 * r + 5))

