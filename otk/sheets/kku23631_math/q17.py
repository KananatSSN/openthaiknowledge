"""ข้อ 17 — six fair tosses with three heads: C(6, 3)/2⁶ = 20/64 = 5/16.

The answer is the probability. ``check`` lists all 64 outcomes."""

PARAMS = {'n': 6}
ANSWER = 5 / 16
VARIANTS = [{'n': 4}, {'n': 8}, {'n': 2}]


def solve(n=6):
    from math import comb
    return comb(n, n // 2) / 2 ** n


def check(n=6):
    from itertools import product
    hits = sum(1 for t in product((0, 1), repeat=n) if 2 * sum(t) == n)
    return hits / 2 ** n
