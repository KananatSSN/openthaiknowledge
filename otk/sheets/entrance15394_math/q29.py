"""ข้อ 29 — u points along (2, 1); against (1, 1) tan θ = (1 − 1/2)/(1 + 1/2) = 1/3.

``check`` measures the angle."""
from math import atan2, tan

PARAMS = {'m': 2}                               # perpendicular to i − mj
ANSWER = 3
VARIANTS = [{'m': 5}]


def solve(m=2):
    return 9 * (m - 1) / (m + 1)


def check(m=2):
    b = 1
    a = next(a for a in range(-50, 51) if a * 1 - m * b == 0)
    return 9 * tan(abs(atan2(b, a) - atan2(1, 1)))
