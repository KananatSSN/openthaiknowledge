"""ข้อ 91 — The truth table has the same value in 5 of its 8 rows.

``check`` works with sets of rows instead; iff = False takes p ∨ q in place of p ↔ q."""
from itertools import product

PARAMS = {'iff': True}
ANSWER = 5
VARIANTS = [{'iff': False}]


def solve(iff=True):
    count = 0
    for p, q, r in product((True, False), repeat=3):
        count += (((p == q) if iff else (p or q)) or not r) == (not p or (q and r))
    return count


def check(iff=True):
    rows = set(range(8))
    P, Q, R = {k for k in rows if k & 4}, {k for k in rows if k & 2}, {k for k in rows if k & 1}
    left = (rows - (P ^ Q) if iff else P | Q) | (rows - R)
    right = (rows - P) | (Q & R)
    return len(rows - (left ^ right))
