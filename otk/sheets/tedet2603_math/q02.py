"""ข้อ 2 — b + c = 3 − 4 = −1.

``check`` uses concrete numbers; d is the 3."""
from math import sqrt

PARAMS = {'d': 3}
ANSWER = 1
VARIANTS = [{'d': 6}]


def solve(d=3):
    return abs(d - 4)


def check(d=3):
    out = set()
    for a in (-2.5, 0.0, 7.0):
        b, c = a + d, -4 - a
        out.add(sqrt((b + c) ** 2))
    return out.pop() if len(out) == 1 else None

