"""ข้อ 28 — ก is true (with p ↔ q both sides are true), ข is not an equivalence, so the total is 15.

``w1`` and ``w2`` are the bracketed numbers. ``check`` compares whole truth tables as bit masks."""
from itertools import product

PARAMS = {'w1': 15, 'w2': 30}
ANSWER = 15
VARIANTS = [{'w1': 7}, {'w2': 4}, {'w1': 20, 'w2': 1}]


def solve(w1=15, w2=30):
    rows = list(product((True, False), repeat=3))
    first = all(((p == q) or (not p or r)) == (not r or (p or not q)) for p, q, r in rows if p == q)
    second = all(((not p or q) and (not q or r)) == (not (p and q) or r) for p, q, r in rows)
    return w1 * first + w2 * second


def check(w1=15, w2=30):
    p, q, r, one = 0b11110000, 0b11001100, 0b10101010, 0b11111111
    iff = one ^ (p ^ q)
    left, right = iff | (one ^ p) | r, (one ^ r) | p | (one ^ q)
    first = iff & (left ^ right) == 0
    second = (((one ^ p) | q) & ((one ^ q) | r)) == ((one ^ (p & q)) | r)
    return (w1 if first else 0) + (w2 if second else 0)
