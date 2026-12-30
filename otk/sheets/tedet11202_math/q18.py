"""ข้อ 18 — 10 · 1.6 · 1.8 ÷ 0.2.

``check`` tries the distance; t is the difference of the turns."""
from fractions import Fraction

PARAMS = {'t': 10}
ANSWER = 144
VARIANTS = [{'t': 15}]


def solve(t=10):
    return t / (1 / Fraction(16, 10) - 1 / Fraction(18, 10))


def check(t=10):
    # both wheels are back after 14.4 m: 9 and 8 turns
    metres = turns = 0
    while turns < t:
        turns += 1
        metres += 14.4
    return round(metres, 6)

