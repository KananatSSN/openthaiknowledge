"""ข้อ 6 — 2! ways round the table for the countries and 3! in each: 2 · 6³.

``check`` seats all nine with one of them fixed."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 3, 'k': 3}
ANSWER = 432
VARIANTS = [{'n': 3, 'k': 2}, {'n': 4, 'k': 2}]


def solve(n=3, k=3):
    return factorial(n - 1) * factorial(k) ** n


def check(n=3, k=3):
    good = 0
    for p in permutations(range(1, n * k)):
        s = [x // k for x in (0, *p)]
        good += sum(s[i] != s[i - 1] for i in range(n * k)) == n
    return good
