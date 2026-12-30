"""ข้อ 11 — 12 for the first cube and 8 for each more.

``check`` counts the wires on a grid; n is the number of cubes."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 44
VARIANTS = [{'n': 7}]


def solve(n=5):
    return 12 + 8 * (n - 1)


def check(n=5):
    balls = set(product(range(n + 1), (0, 1), (0, 1)))
    return sum((x + 1, y, z) in balls for x, y, z in balls) + sum((x, 1, z) in balls for x, y, z in balls if y == 0) + sum((x, y, 1) in balls for x, y, z in balls if z == 0)

