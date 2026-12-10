"""ข้อ 18 — three keys open the three chosen padlocks only when the keys chosen match the locks chosen: 1 of the C(4, 3) = 4 key sets,
1/4.

The answer is the probability. ``check`` lists every choice of locks and keys."""

PARAMS = {'n': 4, 'k': 3}
ANSWER = 0.25
VARIANTS = [{'n': 5}, {'k': 2}, {'n': 6, 'k': 4}]
TOL = 1e-12


def solve(n=4, k=3):
    from math import comb
    return 1 / comb(n, k)


def check(n=4, k=3):
    from itertools import combinations
    picks = list(combinations(range(n), k))
    good = sum(1 for locks in picks for keys in picks if set(locks) == set(keys))
    return good / (len(picks) * len(picks))
