"""ข้อ 3 — (x + b/2)² = −8(y − k): the directrix y = k + 2 fixes k, and y = 0 gives the crossing A on the negative X axis.

``check`` finds A as the point of the X axis equally far from the focus and the directrix."""
from math import hypot, sqrt

PARAMS = {'b': 2, 'd': 4}
ANSWER = 0.5
VARIANTS = [{'d': 6}, {'b': 4, 'd': 10}]


def solve(b=2, d=4):
    h, k = -b / 2, d - 2
    return k / (h - (h - sqrt(8 * k)))


def check(b=2, d=4):
    h, k = -b / 2, d - 2
    lo, hi = h - 100, h                 # A lies left of the vertex
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if hypot(mid - h, k - 2) > d else (lo, mid)
    return (k - 0) / (h - lo)
