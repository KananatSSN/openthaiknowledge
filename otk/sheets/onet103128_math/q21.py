"""ข้อ 21 — C has (5 − 2) + (4 − 2) = 5 members, so its power set has 2⁵ = 32.

``check`` builds the sets and lists the subsets."""
from itertools import combinations

PARAMS = {'a': 5, 'b': 4, 'both': 2}
ANSWER = 32
VARIANTS = [{'both': 1}, {'a': 6}]


def solve(a=5, b=4, both=2):
    return 2 ** (a + b - 2 * both)


def check(a=5, b=4, both=2):
    A, B = set(range(a)), set(range(a - both, a - both + b))
    C = (A - B) | (B - A)
    return sum(1 for k in range(len(C) + 1) for _ in combinations(C, k))
