"""ข้อ 29 — w = (2, 3), so w − v = (1, 1).

``check`` tries whole numbers."""
from math import hypot

PARAMS = {'uw': -11, 'vw': 8}
ANSWER = 1.4142135623730951
VARIANTS = [{'uw': -12, 'vw': 3}, {'uw': 13, 'vw': 2}]


def solve(uw=-11, vw=8):
    y = (2 * vw - uw) / 9
    return hypot(vw - 2 * y - 1, y - 2)


def check(uw=-11, vw=8):
    return next(hypot(x - 1, y - 2) for x in range(-50, 51) for y in range(-50, 51) if 2 * x - 5 * y == uw and x + 2 * y == vw)
