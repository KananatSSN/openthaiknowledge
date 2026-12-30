"""ข้อ 27 — 2 · 1 · 3.

``check`` lists all meals; d is the number of drinks."""
from itertools import product

PARAMS = {'d': 3}
ANSWER = 6
VARIANTS = [{'d': 4}]


def solve(d=3):
    return 1 * 2 * 1 * d


def check(d=3):
    return sum(rice == 0 for rice, noodle, soup, drink in product(range(3), range(2), range(1), range(d)))

