"""ข้อ 12 — The buildings are 60/tan 30° = 60√3 apart, which is also the height of A; B has 60√3 − 60.

``check`` tries the height with halving; d is the 60."""
from math import atan, radians, sqrt

PARAMS = {'d': 60}
ANSWER = 43.923048454132626
TOL = 1e-06
VARIANTS = [{'d': 40}]


def solve(d=60):
    return d * sqrt(3) - d


def check(d=60):
    low, high = 0, 1000
    for _ in range(80):
        b = (low + high) / 2                                   # 45°: the distance is b + d
        low, high = (b, high) if atan(d / (b + d)) > radians(30) else (low, b)
    return b

