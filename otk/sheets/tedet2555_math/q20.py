"""ข้อ 20 — 3/4 h in all: 12t + 30(3/4 − t) = 15.

``check`` tries the minutes; v is the average 20 km/h."""
from fractions import Fraction

PARAMS = {'v': 20}
ANSWER = 25
VARIANTS = [{'v': 15}]


def solve(v=20):
    whole = Fraction(15, v)
    return 60 * (30 * whole - 15) / 18


def check(v=20):
    for m in range(1, 76):
        first = Fraction(12 * m, 60)
        if first < 15 and Fraction(m, 60) + (15 - first) / 30 == Fraction(15, v):
            return m
    return None

