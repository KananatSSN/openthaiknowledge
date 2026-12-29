"""ข้อ 46 — 2⁶ less the two with one mark only.

``check`` lists the tables."""
from itertools import product

PARAMS = {'cells': 6}
ANSWER = 62
VARIANTS = [{'cells': 4}, {'cells': 9}]


def solve(cells=6):
    return 2 ** cells - 2


def check(cells=6):
    return sum('O' in t and 'X' in t for t in product('OX', repeat=cells))
