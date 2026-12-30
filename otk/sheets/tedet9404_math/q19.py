"""ข้อ 19 — 20 g and 15 g.

``check`` mixes in small portions; g is the green paint."""
from fractions import Fraction

PARAMS = {'g': 35}
ANSWER = 35
VARIANTS = [{'g': 42}]


def solve(g=35):
    return Fraction(4, 7) * g + Fraction(5, 12) * 36


def check(g=35):
    yellow = 0
    for total, y, other in ((g, 4, 3), (36, 5, 7)):
        while total > 0:
            total -= y + other
            yellow += y
    return yellow

