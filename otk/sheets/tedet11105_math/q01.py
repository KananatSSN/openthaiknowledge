"""ข้อ 1 — 40,000 cm.

``check`` walks the steps; s is the length of a step."""
from fractions import Fraction

PARAMS = {'s': 50}
ANSWER = 800
VARIANTS = [{'s': 40}]


def solve(s=50):
    return Fraction(4, 10) * 100000 / s


def check(s=50):
    steps = way = 0
    while way < 40000:
        way += s
        steps += 1
    return steps

