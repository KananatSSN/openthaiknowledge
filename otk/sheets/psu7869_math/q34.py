"""ข้อ 34 — head and secretary from 5 (20 ways), less the 4 with Nadech as secretary: 16.

The answer is the count. ``check`` lists the pairs."""

PARAMS = {'n': 5}
ANSWER = 16
VARIANTS = [{'n': 3}, {'n': 6}, {'n': 10}]


def solve(n=5):
    return n * (n - 1) - (n - 1)


def check(n=5):
    from itertools import permutations
    return sum(1 for h, s in permutations(range(n), 2) if s != 0)
