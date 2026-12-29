"""ข้อ 13 — The hexagons form a chain, so there are 3·2·2·2·2 = 48 ways.

``check`` tries every colouring."""
from itertools import product

PARAMS = {'hexagons': 5, 'colours': 3}
ANSWER = 48
VARIANTS = [{'colours': 4}, {'hexagons': 6}, {'hexagons': 4, 'colours': 5}]


def solve(hexagons=5, colours=3):
    return colours * (colours - 1) ** (hexagons - 1)


def check(hexagons=5, colours=3):
    return sum(all(a != b for a, b in zip(c, c[1:])) for c in product(range(colours), repeat=hexagons))
