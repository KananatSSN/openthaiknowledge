"""ข้อ 4 — XY = 6/4, AY = 5/4, so the perimeter is 6 + 6 + 3.75 + 1.5 = 17.25.

``check`` uses coordinates; ax is AX."""
from math import hypot, sqrt

PARAMS = {'ax': 2}
ANSWER = 17.25
VARIANTS = [{'ax': 4}]


def solve(ax=2):
    k = ax / 8
    return 6 + (8 - ax) + 5 * (1 - k) + 6 * k


def check(ax=2):
    # A = (0, 0), B = (8, 0)
    x = (64 + 25 - 36) / 16
    y = sqrt(25 - x * x)
    k = ax / 8
    X, Y = (ax, 0), (k * x, k * y)
    return round(6 + 8 - ax + hypot(x - Y[0], y - Y[1]) + hypot(Y[0] - X[0], Y[1] - X[1]), 9)
