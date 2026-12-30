"""ข้อ 8 — 2 · 527.5 ÷ 25 − 24.2.

``check`` takes the triangle away from a rectangle; s is ten times the area."""
from fractions import Fraction

PARAMS = {'s': 5275}
ANSWER = 18
VARIANTS = [{'s': 5400}]


def solve(s=5275):
    return Fraction(2 * s, 250) - Fraction(242, 10)


def check(s=5275):
    return next(b for b in range(1, 25) if 10 * 25 * b + Fraction((242 - 10 * b) * 25, 2) == s)

