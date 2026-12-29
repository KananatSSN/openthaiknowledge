"""ข้อ 43 — 2 · 2 · 2.

``check`` lists the answers."""
from itertools import product

PARAMS = {'friends': 3}
ANSWER = 8
VARIANTS = [{'friends': 4}]


def solve(friends=3):
    return 2 ** friends


def check(friends=3):
    return len(set(product(('yes', 'no'), repeat=friends)))
