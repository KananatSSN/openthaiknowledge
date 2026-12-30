"""ข้อ 3 — Five centres in each figure.

``check`` collects the centres as points; p is the number of petals of the first figure."""
from math import cos, pi, sin

PARAMS = {'p': 4}
ANSWER = 10
VARIANTS = [{'p': 6}]


def solve(p=4):
    first = 1 + p
    second = 1 + 4
    return first + second


def check(p=4):
    # the arcs pass through the centre, so their centres are on the big circle, one between two petals
    one = {(0, 0)} | {(round(cos(2 * pi * (k + 0.5) / p), 6), round(sin(2 * pi * (k + 0.5) / p), 6)) for k in range(p)}
    circles = [(0, 0, 3), (0, 0, 2), (0, 0, 1), (2, 0, 1), (-2, 0, 1), (0, 2, 1), (0, -2, 1)]
    two = {(x, y) for x, y, _ in circles}
    return len(one) + len(two)

