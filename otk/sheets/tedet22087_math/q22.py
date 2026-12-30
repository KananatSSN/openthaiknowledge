"""ข้อ 22 — DBC is 4 times DEC, and ABC is 24/16 of DBC.

``check`` uses coordinates; t is the area of DEC."""
from fractions import Fraction

PARAMS = {'t': 20}
ANSWER = 120
VARIANTS = [{'t': 30}]


def solve(t=20):
    return t * 4 * 24 // 16


def check(t=20):
    height = Fraction(2 * t, 4)              # of D above BC
    top = height * (8 + 16) / 16
    return top * (12 + 4) / 2

