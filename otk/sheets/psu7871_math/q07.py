"""ข้อ 7 — ordered draws of three of nine cards: 504; arithmetic ones have difference ±1, …, ±4: 2(7 + 5 + 3 + 1) = 32, so 4/63.

The answer is the probability. ``check`` lists every draw."""

PARAMS = {'n': 9, 'k': 3}
ANSWER = 4 / 63
VARIANTS = [{'n': 10}, {'n': 6}, {'k': 4}]
TOL = 1e-12


def solve(n=9, k=3):
    from math import perm
    count = 0
    for d in range(1, n):
        count += 2 * max(0, n - (k - 1) * d)
    return count / perm(n, k)


def check(n=9, k=3):
    from itertools import permutations
    seqs = list(permutations(range(1, n + 1), k))
    good = sum(1 for s in seqs if len({b - a for a, b in zip(s, s[1:])}) == 1)
    return good / len(seqs)
