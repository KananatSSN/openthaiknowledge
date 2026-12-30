"""ข้อ 2 — tan t · tan(90° − t) = 1 pairs all the factors above and below: t = 1.

``check`` evaluates it; last is the last angle of the numerator."""
from math import radians, tan

PARAMS = {'last': 85}
ANSWER = 1
VARIANTS = [{'last': 80}]


def solve(last=85):
    return tan(radians(5)) * tan(radians(last))


def check(last=85):
    top = bottom = 1
    for d in (5, 25, 35, 55, 65, last):
        top *= tan(radians(d))
    for d in (10, 20, 40, 50, 70, 80):
        bottom *= tan(radians(d))
    return top / bottom
