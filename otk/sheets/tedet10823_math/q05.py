"""ข้อ 5 — The second graph is the first one moved 4 to the right.

``check`` finds the points at several heights; p is the 3 of x + 3."""
from math import sqrt

PARAMS = {'p': 3}
ANSWER = 4
VARIANTS = [{'p': 5}]


def solve(p=3):
    return p + 1


def check(p=3):
    out = set()
    for y in (0, 1, 3.5):
        half = sqrt((4 - y) / 2)
        out.add(round((1 + half) - (-p + half), 9))
    return out.pop() if len(out) == 1 else None

