"""ข้อ 46 — 2πr² + 2V/r is least when 2πr³ = V = πr²h, so h = 2r.

``check`` narrows down the best radius."""
from math import pi

PARAMS = {'lids': 2}                            # ends of the can
ANSWER = 2
VARIANTS = [{'lids': 1}]
TOL = 1e-6


def solve(lids=2):
    return lids


def check(lids=2):
    def area(r):
        return lids * pi * r * r + 2 / r        # volume 1
    lo, hi = 0.01, 10.0
    for _ in range(200):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if area(p) < area(q) else (p, hi)
    return 1 / (pi * lo ** 3)
