"""ข้อ 22 — Every sum with −4 or −5 is negative and every sum with 6 is positive: 3 · 2 = 6.

``check`` counts below zero with sorted wheels; last is the 6."""
from itertools import product

PARAMS = {'last': 6}
ANSWER = 6
VARIANTS = [{'last': 2}]


def solve(last=6):
    return sum(a + b < 0 for a, b in product((1, -2, -3), (-4, -5, last)))


def check(last=6):
    total = 0
    for b in (-4, -5, last):
        total += len([a for a in (1, -2, -3) if a < -b])
    return total

