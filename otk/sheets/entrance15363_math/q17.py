"""ข้อ 17 — the two add to π/2, so arccos x = π/3 and x = 1/2; then subtract arctan 1.

``check`` finds x by halving."""
from math import acos, asin, atan, cos, pi

PARAMS = {'gap': 6, 'k': 2}             # the gap is π/6
ANSWER = 0.2617993877991494
VARIANTS = [{'k': 0}, {'gap': -6, 'k': 0}]


def solve(gap=6, k=2):
    angle = pi / 4 + pi / (2 * gap)
    return angle - atan(k * cos(angle))


def check(gap=6, k=2):
    lo, hi = -1.0, 1.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if acos(x) - asin(x) > pi / gap else (lo, x)
    return acos(lo) - atan(k * lo)
