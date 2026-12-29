"""ข้อ 25 — 5 shirts · 3 trousers · (4 ties or none) = 75.

``check`` lists the outfits."""
from itertools import product

PARAMS = {'shirts': 5, 'trousers': 3, 'ties': 4}
ANSWER = 75
VARIANTS = [{'ties': 6}, {'shirts': 7}, {'trousers': 2, 'ties': 1}]


def solve(shirts=5, trousers=3, ties=4):
    return shirts * trousers * (ties + 1)


def check(shirts=5, trousers=3, ties=4):
    return len(list(product(range(shirts), range(trousers), [None, *range(ties)])))
