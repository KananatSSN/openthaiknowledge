"""ข้อ 24 — Each number is in six of the ten sums.

``check`` adds the sums; c lists the numbers."""
from itertools import combinations

PARAMS = {'c': (1, 3, 5, 10, 20)}
ANSWER = 234
VARIANTS = [{'c': (1, 3, 6, 10, 20)}]


def solve(c=(1, 3, 5, 10, 20)):
    return 6 * sum(c)


def check(c=(1, 3, 5, 10, 20)):
    sums = {a + b + d for a, b, d in combinations(c, 3)}
    assert len(sums) == 10
    return sum(sums)

