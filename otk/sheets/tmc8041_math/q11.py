"""ข้อ 11 — 2 · 4ˣ = 4ˣ + 64 gives 4ˣ = 64 and x = 3, a positive odd whole number.

``check`` bisects the equation; k is the number 64."""
from math import log

PARAMS = {'k': 64}
ANSWER = 3
VARIANTS = [{'k': 8}]


def solve(k=64):
    return log(k, 4)


def check(k=64):
    lo, hi = -20.0, 20.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 * 2 ** (2 * x) < 4 ** x + k else (lo, x)
    return round(lo, 9)
