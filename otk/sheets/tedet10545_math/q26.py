"""ข้อ 26 — 6 steps of 20 m over 400 m.

``check`` climbs line by line; k is the number of lines between A and B."""
from fractions import Fraction

PARAMS = {'k': 5}
ANSWER = 30
VARIANTS = [{'k': 7}]


def solve(k=5):
    return Fraction(20 * (k + 1), 400) * 100


def check(k=5):
    up = 0
    for _ in range(k):
        up += 20
    up += 20
    return next(p for p in range(1, 101) if p * 400 == 100 * up)

