"""ข้อ 58 — for a = 2 the set B has neither 2 nor 3: 4 sets; for a = 3 it has no 3, and 4 is in no subset of A: 8 sets.

The printed key says 8. ``check`` lists all pairs."""
from itertools import combinations

PARAMS = {'n': 4, 'low': 2}                     # A = {0, …, n − 1}, a ≥ low
ANSWER = 12
VARIANTS = [{'n': 5}, {'low': 1}]


def solve(n=4, low=2):
    return (n - 1 - low) * 2 ** (n - 2) + 2 ** (n - 1)


def check(n=4, low=2):
    A = range(n)
    subsets = [set(c) for k in range(n + 1) for c in combinations(A, k)]
    return sum(a >= low and a not in B and a + 1 not in B for a in A for B in subsets)
