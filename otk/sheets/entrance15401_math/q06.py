"""ข้อ 6 — log xy < 0 means 0 < xy < 1: x and y have the same sign.

``check`` finds the quadrants that hold points."""
from math import log10

PARAMS = {'bars': False}                        # log |xy|, or log xy
ANSWER = '1'
VARIANTS = [{'bars': True}]


def solve(bars=False):
    return '2' if bars else '1'


def check(bars=False):
    G = [k / 4 for k in range(-12, 13) if k]
    q = set()
    for x in G:
        for y in G:
            v = abs(x * y) if bars else x * y
            if v > 0 and log10(v) < 0:
                q.add({(1, 1): 1, (0, 1): 2, (0, 0): 3, (1, 0): 4}[int(x > 0), int(y > 0)])
    return str(({1, 3}, {1, 2, 3, 4}, {1}, {1, 2}).index(q) + 1)
