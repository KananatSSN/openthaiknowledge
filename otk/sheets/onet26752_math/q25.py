"""ข้อ 25 — Only 1 · 4 is a square: 1 of the 10 pairs.

``check`` lists the pairs; n is the 5."""
from itertools import combinations
from math import isqrt

PARAMS = {'n': 5}
ANSWER = 0.1
TOL = 1e-09
VARIANTS = [{'n': 9}]


def solve(n=5):
    good = sum(isqrt(a * b) ** 2 == a * b for a in range(1, n + 1) for b in range(1, a))
    return good / (n * (n - 1) / 2)


def check(n=5):
    squares = {k * k for k in range(1, n * n)}
    pairs = list(combinations(range(1, n + 1), 2))
    return sum(a * b in squares for a, b in pairs) / len(pairs)

