"""ข้อ 20 — choose which 2 of B's 4 elements are in C (C(4, 2) = 6) and any subset of the other 4 elements of A (2⁴ = 16): 96.

The answer is how many C ⊆ A meet B in exactly k elements. ``check`` lists every subset of A."""

from itertools import combinations
from math import comb

PARAMS = {'n': 8, 'm': 4, 'k': 2}
ANSWER = 96
VARIANTS = [{'k': 0}, {'n': 10, 'm': 3, 'k': 1}, {'n': 5, 'm': 5, 'k': 2}]


def solve(n=8, m=4, k=2):
    return comb(m, k) * 2 ** (n - m)


def check(n=8, m=4, k=2):
    A, B = range(n), set(range(m))
    return sum(1 for r in range(n + 1) for C in combinations(A, r) if len(B.intersection(C)) == k)
