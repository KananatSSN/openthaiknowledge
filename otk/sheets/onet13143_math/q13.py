"""ข้อ 13 — 300/tan 30° = 300√3.

``check`` tries the distance with halving; h is the 300."""
from math import atan, radians, sqrt

PARAMS = {'h': 300}
ANSWER = 519.6152422706632
TOL = 1e-06
VARIANTS = [{'h': 200}]


def solve(h=300):
    return h * sqrt(3)


def check(h=300):
    low, high = 0, 10 * h
    for _ in range(80):
        x = (low + high) / 2
        low, high = (x, high) if atan(h / x) > radians(30) else (low, x)
    return low

