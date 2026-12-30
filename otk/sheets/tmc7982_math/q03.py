"""ข้อ 3 — x = 2 arccos(2/3) − π, so sin x = −2 · (2/3)(√5/3) = −4√5/9.

``check`` evaluates the arccosines; v is the number 2/3."""
from math import acos, sin, sqrt

PARAMS = {'v': 2 / 3}
ANSWER = -4 * 5 ** 0.5 / 9
VARIANTS = [{'v': 1 / 3}]


def solve(v=2 / 3):
    return -2 * v * sqrt(1 - v * v)


def check(v=2 / 3):
    return sin(acos(v) - acos(-v))
