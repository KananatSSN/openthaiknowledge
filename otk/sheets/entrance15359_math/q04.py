"""ข้อ 4 — the president is one of the other 9, then 9 and 8 people are left for the other two posts.

``check`` lists the ordered choices."""
from itertools import permutations

PARAMS = {'n': 10}
ANSWER = 648
VARIANTS = [{'n': 8}, {'n': 6}]


def solve(n=10):
    return (n - 1) * (n - 1) * (n - 2)


def check(n=10):
    return sum(row[0] != 0 for row in permutations(range(n), 3))
