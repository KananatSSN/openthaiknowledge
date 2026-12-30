"""ข้อ 17 — mx² + ny² = 1 has its long axis on the X axis when m < n: 6 of 16 pairs, 3/8.

``check`` compares the half-axes for all pairs; the set is the parameter."""
from itertools import product
from math import comb

PARAMS = {'numbers': (2, 5, 6, 3)}
ANSWER = 3 / 8
VARIANTS = [{'numbers': (2, 5, 6, 3, 7)}]


def solve(numbers=(2, 5, 6, 3)):
    return comb(len(numbers), 2) / len(numbers) ** 2


def check(numbers=(2, 5, 6, 3)):
    pairs = list(product(numbers, repeat=2))
    return sum(m ** -0.5 > n ** -0.5 for m, n in pairs) / len(pairs)
