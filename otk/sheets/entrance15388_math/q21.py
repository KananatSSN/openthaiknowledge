"""ข้อ 21 — 25 − a · b = 23, so |b| cos θ = 2/5.

``check`` takes a vector b that fits and measures the angle."""
from math import acos, cos, hypot

PARAMS = {'v': 23}
ANSWER = 0.4
VARIANTS = [{'v': 30}, {'v': 20}]


def solve(v=23):
    return (25 - v) / 5


def check(v=23):
    b = ((25 - v - 4) / 3, 1)                   # 3x + 4y = 25 − v with y = 1
    size = hypot(*b)
    return size * cos(acos((3 * b[0] + 4 * b[1]) / (5 * size)))
