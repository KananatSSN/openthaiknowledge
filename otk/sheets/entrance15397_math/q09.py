"""ข้อ 9 — L has slope 3/2: y = 3x/2 + 9/2, with intercepts −3 and 9/2.

``check`` walks from the point along (2, 3)."""
from fractions import Fraction as F

PARAMS = {'y0': 6}
ANSWER = 1.5
VARIANTS = [{'y0': 3}]


def solve(y0=6):
    c = y0 - 1.5
    return c - c / 1.5


def check(y0=6):
    x = 1 + 2 * F(-y0, 3)                       # y0 + 3t = 0
    y = y0 + 3 * F(-1, 2)                       # 1 + 2t = 0
    return float(x + y)
