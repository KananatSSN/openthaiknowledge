"""ข้อ 25 — Both numbers must be odd: 3 of the 10 pairs.

``check`` lists the pairs; n is the 5."""
from itertools import combinations
from math import comb

PARAMS = {'n': 5}
ANSWER = 0.3
TOL = 1e-09
VARIANTS = [{'n': 6}]


def solve(n=5):
    return comb((n + 1) // 2, 2) / comb(n, 2)


def check(n=5):
    pairs = list(combinations(range(1, n + 1), 2))
    return sum(a * b % 2 for a, b in pairs) / len(pairs)
