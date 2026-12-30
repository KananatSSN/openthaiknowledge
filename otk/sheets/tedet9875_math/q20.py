"""ข้อ 20 — The bases fill the 90 cm of the middle line.

``check`` cuts the middle line into pieces; w is the length."""
from fractions import Fraction

PARAMS = {'w': 90}
ANSWER = 675
VARIANTS = [{'w': 80}]


def solve(w=90):
    return Fraction(w * 15, 2)


def check(w=90):
    cuts = [0, 3, 10, 20, 31, 47, 64, 73, 84, w]
    return sum((b - a) * 15 for a, b in zip(cuts, cuts[1:])) / 2

