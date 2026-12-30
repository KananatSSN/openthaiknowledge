"""ข้อ 11 — tan t · tan(90° − t) = 1 pairs all the factors: A = B = 1 and A + B = 2.

``check`` evaluates the products; last is the last angle of A."""
from math import radians, tan

PARAMS = {'last': 85}
ANSWER = 2
VARIANTS = [{'last': 80}]


def solve(last=85):
    return tan(radians(5)) * tan(radians(last)) + 1


def check(last=85):
    A = B = 1
    for d in (5, 25, 35, 55, 65, last):
        A *= tan(radians(d))
    for d in (10, 20, 40, 50, 70, 80):
        B *= tan(radians(d))
    return A + B
