"""ข้อ 22 — 90 ways in all, less the 3 · 6 with both science members at one place: 72.

``check`` lists all ways to send six people; both = True keeps the science members together instead."""
from itertools import product

PARAMS = {'both': False}
ANSWER = 72
VARIANTS = [{'both': True}]


def solve(both=False):
    return 18 if both else 90 - 18


def check(both=False):
    return sum(all(t.count(p) == 2 for p in range(3)) and (t[0] == t[1]) == both for t in product(range(3), repeat=6))
