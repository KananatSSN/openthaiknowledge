"""ข้อ 1 — |B ∪ C| = 5 + 6 − 3 = 8, times the 10 members of A.

``check`` builds a C and lists the pairs."""
from itertools import product

PARAMS = {'c': 6, 'both': 3}
ANSWER = 80
VARIANTS = [{'both': 2}, {'c': 8}]


def solve(c=6, both=3):
    return 10 * (5 + c - both)


def check(c=6, both=3):
    B = [1, 3, 5, 7, 9]
    C = B[:both] + [100 + k for k in range(c - both)]
    return len(set(product(range(1, 11), {*B, *C})))
