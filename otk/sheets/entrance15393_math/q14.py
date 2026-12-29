"""ข้อ 14 — Slopes 3/4 and 1/2: cos θ = (4·2 + 3·1)/(5√5) = 11/(5√5).

``check`` subtracts the two angles."""
from math import atan, cos, sqrt

PARAMS = {'m': 0.75}
ANSWER = 11 / (5 * sqrt(5))
VARIANTS = [{'m': 1}]


def solve(m=0.75):
    return abs(1 + m / 2) / (sqrt(1 + m * m) * sqrt(5) / 2)


def check(m=0.75):
    return cos(atan(m) - atan(0.5))
