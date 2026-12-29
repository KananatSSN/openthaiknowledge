"""ข้อ 19 — sec C = cosec B = 5/3, cot B = 4/3 and cosec A = 1.

``check`` works from the angles."""
from math import atan, cos, pi, sin, tan

PARAMS = {'t': 0.75}
ANSWER = 2.2222222222222223
VARIANTS = [{'t': 1}, {'t': 4 / 3}]


def solve(t=0.75):
    return (1 + t * t) ** 0.5 / t / t


def check(t=0.75):
    B = atan(t)
    C = pi / 2 - B
    return 1 / cos(C) / tan(B) / sin(pi / 2)
