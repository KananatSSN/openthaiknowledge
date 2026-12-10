"""ข้อ 9 — 3 trousers × 5 shirts × 2 pairs of shoes = 30 outfits (option 3).

The answer is the number of outfits. ``check`` lists them."""

PARAMS = {'t': 3, 's': 5, 'sh': 2}
ANSWER = 30
VARIANTS = [{'t': 4}, {'sh': 3}, {'t': 2, 's': 6, 'sh': 4}]


def solve(t=3, s=5, sh=2):
    return t * s * sh


def check(t=3, s=5, sh=2):
    from itertools import product
    return len(list(product(range(t), range(s), range(sh))))
