"""ข้อ 29 — 4 · 3 with chips.

``check`` lists the meals; b is the number of burgers."""
from itertools import product

PARAMS = {'b': 3}
ANSWER = 12
VARIANTS = [{'b': 4}]


def solve(b=3):
    return 4 * b


def check(b=3):
    return sum(side == 'chips' for drink, burger, side in product(range(4), range(b), ('chips', 'nuggets')))

