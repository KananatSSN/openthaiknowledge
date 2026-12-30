"""ข้อ 16 — 4πR³/3 = 2πr³ gives (R/r)³ = 3/2.

``check`` bisects R for r = 1; h is the 2 in the height 2r."""
from math import pi

PARAMS = {'h': 2}
ANSWER = (3 / 2) ** (1 / 3)
VARIANTS = [{'h': 4}]


def solve(h=2):
    return (3 * h / 4) ** (1 / 3)


def check(h=2):
    lo, hi = 0.0, 10.0
    for _ in range(200):
        R = (lo + hi) / 2
        lo, hi = (R, hi) if 4 * pi * R ** 3 / 3 < pi * h else (lo, R)
    return lo
