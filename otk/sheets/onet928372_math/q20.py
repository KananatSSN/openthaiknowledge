"""ข้อ 20 — 2.5 · 3 · 2 = 15.

``check`` fills with half-metre cubes; d is the depth."""
from itertools import product

PARAMS = {'d': 2}
ANSWER = 15
VARIANTS = [{'d': 4}]


def solve(d=2):
    return 2.5 * 3 * d


def check(d=2):
    return sum(1 for _ in product(range(5), range(6), range(2 * d))) / 8
