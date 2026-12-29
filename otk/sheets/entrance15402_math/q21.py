"""ข้อ 21 — 8² = 4p·6, so the width at the focus is 4p = 32/3.

``check`` finds the focus from the definition of the parabola."""
from math import hypot

PARAMS = {'d': 6, 'w': 16}
ANSWER = 32 / 3
VARIANTS = [{'d': 4, 'w': 12}]


def solve(d=6, w=16):
    return (w / 2) ** 2 / d


def check(d=6, w=16):
    lo, hi = 0.0, 100.0
    for _ in range(200):                        # A is as far from (p, 0) as from x = −p
        p = (lo + hi) / 2
        lo, hi = (p, hi) if hypot(d - p, w / 2) > d + p else (lo, p)
    return 4 * lo                               # the point above the focus is 2p high
