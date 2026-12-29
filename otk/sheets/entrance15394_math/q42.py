"""ข้อ 42 — A focal chord of slope m has length 8(1 + 1/m²) = 8 + 1.

``check`` finds the two ends."""
from math import hypot, sqrt

PARAMS = {'m2': 8}                              # the square of the slope
ANSWER = 9
VARIANTS = [{'m2': 1}]


def solve(m2=8):
    return 8 * (1 + 1 / m2)


def check(m2=8):
    m = sqrt(m2)                                # y²/8 = y/m + 2
    d = sqrt(64 / m2 + 64)
    y = ((8 / m + d) / 2, (8 / m - d) / 2)
    return hypot((y[0] ** 2 - y[1] ** 2) / 8, y[0] - y[1])
