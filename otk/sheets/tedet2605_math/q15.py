"""ข้อ 15 — x + 1/x = 7: 47 + 7 = 54.

``check`` uses the root itself; s is the 7."""
from math import sqrt

PARAMS = {'s': 7}
ANSWER = 54
VARIANTS = [{'s': 5}]


def solve(s=7):
    return s * s - 2 + s


def check(s=7):
    x = (s + sqrt(s * s - 4)) / 2
    return round(x * x + x + 1 / x + 1 / (x * x), 6)

