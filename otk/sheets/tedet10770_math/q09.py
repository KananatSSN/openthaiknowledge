"""ข้อ 9 — 1.1° for each km/h.

``check`` goes mark by mark; v is the speed."""
from fractions import Fraction

PARAMS = {'v': 80}
ANSWER = 88
VARIANTS = [{'v': 60}]


def solve(v=80):
    return Fraction(220 * v, 200)


def check(v=80):
    angle = 0
    for _ in range(0, v, 20):
        angle += 22
    return angle

