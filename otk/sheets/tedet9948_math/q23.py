"""ข้อ 23 — Trees on 4 points: 4² = 16.

``check`` tries every choice of bridges; n is the number of places 4."""
from itertools import combinations

PARAMS = {'n': 4}
ANSWER = 16
VARIANTS = [{'n': 5}]


def solve(n=4):
    return n ** (n - 2)


def check(n=4):
    count = 0
    for bridges in combinations(list(combinations(range(n), 2)), n - 1):
        seen = {0}
        for _ in range(n):
            seen |= {v for e in bridges if seen & set(e) for v in e}
        count += len(seen) == n
    return count

