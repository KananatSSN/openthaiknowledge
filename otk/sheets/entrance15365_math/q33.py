"""ข้อ 33 — one right in 5 · 9 ways, two in 10 · 2, three in 10 · 1: 75 of 120.

``check`` lists the 120 ways."""
from fractions import Fraction as F
from itertools import permutations
from math import comb, factorial

PARAMS = {'n': 5, 'low': 1, 'high': 3}
ANSWER = 0.625
VARIANTS = [{'high': 2}, {'n': 4, 'high': 2}]


def solve(n=5, low=1, high=3):
    wrong = [1, 0]
    for k in range(2, n + 1):
        wrong.append((k - 1) * (wrong[-1] + wrong[-2]))
    return F(sum(comb(n, k) * wrong[n - k] for k in range(low, high + 1)), factorial(n))


def check(n=5, low=1, high=3):
    ways = list(permutations(range(n)))
    return F(sum(low <= sum(i == v for i, v in enumerate(w)) <= high for w in ways), len(ways))
