"""ข้อ 25 — 60 and 15 minutes on the way.

``check`` works with clock times; e is the end in minutes after midnight."""
from fractions import Fraction

PARAMS = {'e': 720}
ANSWER = 20
VARIANTS = [{'e': 730}]


def solve(e=720):
    return e - (10 * 60 + 25) - 60 - Fraction(60, 4)


def check(e=720):
    leave = next(t for t in range(685, e) if 4 * (e - t) == 685 - 625)
    return leave - 685

