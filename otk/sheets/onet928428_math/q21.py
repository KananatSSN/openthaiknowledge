"""ข้อ 21 — The sums are 3, 4, 5, 6, 7: five numbers.

``check`` lists the pairs; n is the number of cards."""
from itertools import combinations

PARAMS = {'n': 4}
ANSWER = 5
VARIANTS = [{'n': 6}]


def solve(n=4):
    return 2 * n - 3


def check(n=4):
    return len({a + b for a, b in combinations(range(1, n + 1), 2)})

