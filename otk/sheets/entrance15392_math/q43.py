"""ข้อ 43 — 22 = 15 + 7 and 105 = 15·7, so the right side is √15 − √7.

``check`` squares the difference from √15."""
from math import sqrt

PARAMS = {'s': 22, 'p': 105}
ANSWER = 7
VARIANTS = [{'s': 21, 'p': 90}]


def solve(s=22, p=105):
    return next(x for x in range(1, 15) if x + 15 == s and 15 * x == p)


def check(s=22, p=105):
    return (sqrt(15) - sqrt(s - 2 * sqrt(p))) ** 2
