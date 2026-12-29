"""ข้อ 6 — A × A × A has 1,000 members, and every subset is a relation.

``check`` lists the subsets for small sets and reads off the exponent."""
from math import log2

PARAMS = {'n': 10}
ANSWER = 1000                                   # the exponent of 2
VARIANTS = [{'n': 2}, {'n': 5}]


def solve(n=10):
    return n ** 3


def check(n=10):
    pairs = [(a, b) for a in range(n) for b in range(n)]
    count = 1
    for _ in ((p, c) for p in pairs for c in range(n)):
        count *= 2                              # each pair is in or out
    return log2(count) if n < 6 else len(bin(count)) - 3
