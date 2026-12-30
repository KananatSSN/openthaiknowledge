"""ข้อ 12 — 1.25 · 1.16 = 1.45.

``check`` counts people from 10,000 on; r is the second rate."""
from fractions import Fraction

PARAMS = {'r': 16}
ANSWER = 45
VARIANTS = [{'r': 20}]


def solve(r=16):
    return Fraction(125 * (100 + r), 100) - 100


def check(r=16):
    first = 10000 + 2500
    second = first + first * r // 100
    return (second - 10000) / 100

