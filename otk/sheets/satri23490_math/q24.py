"""ข้อ 24 — with c chickens and c − 8 rabbits: 2c + 10 + 4(c − 8) = 62 gives c = 14, rabbits 6: 20 together.

The answer is chickens plus rabbits. ``check`` tries every c."""

from fractions import Fraction

PARAMS = {'legs': 62, 'ducks': 5, 'more': 8}
ANSWER = 20
VARIANTS = [{'legs': 74}, {'ducks': 8, 'legs': 68}, {'more': 2, 'legs': 50}]


def solve(legs=62, ducks=5, more=8):
    c = Fraction(legs - 2 * ducks + 4 * more, 6)
    v = 2 * c - more
    return int(v) if v.denominator == 1 else float(v)


def check(legs=62, ducks=5, more=8):
    return next((2 * c - more for c in range(more, 1000) if 2 * c + 2 * ducks + 4 * (c - more) == legs), None)
