"""ข้อ 22 — |x − 2|/(x − 2) = −1 on the left of 2.

``check`` evaluates close to 2."""
from math import sqrt

PARAMS = {'side': -1}
ANSWER = -1
VARIANTS = [{'side': 1}]


def solve(side=-1):
    return side


def check(side=-1):
    v = {round(sqrt((x - 2) ** 2) / (x - 2), 9) for x in (2 + side * 10.0 ** -k for k in range(1, 7))}
    r, = v
    return r
