"""ข้อ 5 — 2 1/8 + 12 7/8.

``check`` works in eighths and halves twice; s is the amount before the trip in eighths."""
from fractions import Fraction

PARAMS = {'s': 68}
ANSWER = 15
VARIANTS = [{'s': 100}]


def solve(s=68):
    return Fraction(s, 8) / 4 + 12 + Fraction(7, 8)


def check(s=68):
    left = Fraction(s)
    for _ in range(2):
        left /= 2
    return (left + 8 * 12 + 7) / 8

