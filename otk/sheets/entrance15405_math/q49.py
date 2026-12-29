"""ข้อ 49 — The wife has 9 places, 2 of them beside the husband.

``check`` seats two of ten people."""
from fractions import Fraction as F
from itertools import permutations

PARAMS = {'pairs': 5}
ANSWER = F(2, 9)
VARIANTS = [{'pairs': 4}]


def solve(pairs=5):
    return F(2, 2 * pairs - 1)


def check(pairs=5):
    n = 2 * pairs
    v = [(a - b) % n in (1, n - 1) for a, b in permutations(range(n), 2)]
    return F(sum(v), len(v))
