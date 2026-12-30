"""ข้อ 7 — The first statement is false exactly when q and r differ; (p → q) → r is false for r false and p → q true, so q is true and p is free: two cases.

The printed key says one. ``check`` runs through the truth values; first is the truth value of the first statement."""
from itertools import product

PARAMS = {'first': False}
ANSWER = 2
VARIANTS = [{'first': True}]


def solve(first=False):
    # q = r = false and p → q true: p false
    return 1 if first else 2


def check(first=False):
    count = 0
    for p, q, r in product((True, False), repeat=3):
        if ((p == q) == (p == r)) == first:
            count += not (not (not p or q) or r)
    return count
