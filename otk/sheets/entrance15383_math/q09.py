"""ข้อ 9 — (A − B) ∪ B = A ∪ B leaves {3, 7} outside: 2² subsets.

``check`` lists the subsets."""
from itertools import combinations

PARAMS = {'B': (2, 4, 6, 8, 10)}
ANSWER = 4
VARIANTS = [{'B': (2, 4, 6)}, {'B': (3, 4, 7, 8)}]


def solve(B=(2, 4, 6, 8, 10)):
    return 2 ** (10 - len({1, 2, 5, 6, 9, 10, *B}))


def check(B=(2, 4, 6, 8, 10)):
    A = {1, 2, 5, 6, 9, 10}
    left = [n for n in range(1, 11) if not ((n in A and n not in B) or n in B)]
    return sum(1 for k in range(len(left) + 1) for _ in combinations(left, k))
