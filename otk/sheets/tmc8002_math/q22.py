"""ข้อ 22 — a + b + c = 0 has 37 solutions, less the zero vector: 36 of 343.

``check`` lists the vectors; m is the largest part."""
from itertools import product

PARAMS = {'m': 3}
ANSWER = 36 / 343
VARIANTS = [{'m': 2}]


def solve(m=3):
    # centred hexagonal number less 1
    return 3 * m * (m + 1) / (2 * m + 1) ** 3


def check(m=3):
    vectors = list(product(range(-m, m + 1), repeat=3))
    return sum(any(v) and sum(v) == 0 for v in vectors) / len(vectors)
