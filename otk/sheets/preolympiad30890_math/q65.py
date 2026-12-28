"""ข้อ 65 — 2πr·20 = 200 gives r = 5/π, so V = π·25/π²·20 = 500/π.

``check`` uses V = (side area)·r/2."""
import math

PARAMS = {'side': 200, 'h': 20}
ANSWER = 500 / math.pi
VARIANTS = [{'h': 10}, {'side': 120, 'h': 6}, {'side': 90, 'h': 15}]


def solve(side=200, h=20):
    r = side / (2 * math.pi * h)
    return math.pi * r * r * h


def check(side=200, h=20):
    lo, hi = 0.0, 1000.0
    for _ in range(100):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if 2 * math.pi * r * h < side else (lo, r)
    return side * r / 2
