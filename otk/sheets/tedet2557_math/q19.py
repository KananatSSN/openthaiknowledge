"""ข้อ 19 — Unfolded: 60 and 40 + 40.

``check`` searches the point on BC; h is the height 40."""
from math import hypot

PARAMS = {'h': 40}
ANSWER = 100
VARIANTS = [{'h': 5}]


def solve(h=40):
    return hypot(60, 40 + h)


def check(h=40):
    low, high = 0.0, 60.0
    way = lambda x: hypot(40, x) + hypot(h, 60 - x)
    for _ in range(200):
        p, q = low + (high - low) / 3, high - (high - low) / 3
        low, high = (low, q) if way(p) < way(q) else (p, high)
    return round(way(low), 6)

