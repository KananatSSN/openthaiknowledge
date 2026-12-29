"""ข้อ 14 — Three layers of 2 kinds and two different creams in order: 2³·6·5 = 240.

``check`` lists the cakes."""
from itertools import permutations, product

PARAMS = {'kinds': 2, 'creams': 6}
ANSWER = 240
VARIANTS = [{'kinds': 3}, {'creams': 5}, {'kinds': 4, 'creams': 3}]


def solve(kinds=2, creams=6):
    return kinds ** 3 * creams * (creams - 1)


def check(kinds=2, creams=6):
    return len(set(product(product(range(kinds), repeat=3), permutations(range(creams), 2))))
