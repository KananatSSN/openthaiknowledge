"""ข้อ 49 — (50 + 30 − 10)/100 = 0.7.

``check`` lines the students up and counts."""
from fractions import Fraction as F

PARAMS = {'both': 10}
ANSWER = 0.7
VARIANTS = [{'both': 20}]


def solve(both=10):
    return F(50 + 30 - both, 100)


def check(both=10):
    sport, music = set(range(50)), set(range(50 - both, 80 - both))
    return F(len(sport | music), 100)
