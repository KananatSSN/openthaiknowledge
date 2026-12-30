"""ข้อ 17 — The powers of x, y and z cancel: √(1600/4) = 20.

``check`` puts numbers in for x, y and z; c is the 160."""
from math import sqrt

PARAMS = {'c': 160}
ANSWER = 20
TOL = 1e-06
VARIANTS = [{'c': 90}]


def solve(c=160):
    return sqrt(10 * c / 4)


def check(c=160):
    v = {round(sqrt(10 * x * y ** 3 * z ** 5) * sqrt(c / (x ** 3 * y ** 4 * z ** 5)) / sqrt(4 / (x * x * y)), 6) for x in (1, 2, 3) for y in (1, 2, 5) for z in (1, 2)}
    return v.pop() if len(v) == 1 else None

