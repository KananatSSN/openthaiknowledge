"""ข้อ 84 — The left limit is 12/8 = 3/2 and the root part tends to 1/4, so g → 5/4 and x²g(x) → 5.

``check`` evaluates near 2; p is the power of x in front of g."""
from math import sqrt

PARAMS = {'p': 2}
ANSWER = 5
VARIANTS = [{'p': 3}]
TOL = 1e-5


def solve(p=2):
    return 2 ** p * (3 / 2 - 1 / 4)


def check(p=2):
    h = 1e-6
    a, b = 2 - h, 2 + h
    left = (a ** 3 - 8) / (a ** 3 - 4 * a)
    return b ** p * (left - (sqrt(b + 2) - 2) / (b - 2))
