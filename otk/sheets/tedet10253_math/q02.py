"""ข้อ 2 — 2,800 ml in four times.

``check`` pours with all sizes; v is the water at the end."""
from fractions import Fraction

PARAMS = {'v': 6200}
ANSWER = 700
VARIANTS = [{'v': 6600}]


def solve(v=6200):
    return Fraction(v - 3400, 4)


def check(v=6200):
    return next(c for c in range(1, 5000) if 3400 + c + c + c + c == v)

