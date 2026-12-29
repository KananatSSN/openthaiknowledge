"""ข้อ 7 — f(1) is 4 or 5, and the rest go in 4! ways.

``check`` lists the functions."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 5, 'k': 3}
ANSWER = 48
VARIANTS = [{'k': 2}, {'n': 6}]


def solve(n=5, k=3):
    return (n - k) * factorial(n - 1)


def check(n=5, k=3):
    return sum(p[0] > k for p in permutations(range(1, n + 1)))
