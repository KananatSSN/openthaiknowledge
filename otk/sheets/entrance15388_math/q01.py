"""ข้อ 1 — p is true, q and r are false, so only p → ~r is true.

``check`` searches the truth table."""
from itertools import product

PARAMS = {'deny_r': False}                      # (p ∧ ~q) → (q ∨ r), or q ∨ ~r
ANSWER = '2'
VARIANTS = [{'deny_r': True}]


def solve(deny_r=False):
    p, q, r = True, False, deny_r
    return ', '.join(str(i) for i, t in enumerate((not p or q, not p or not r, p and q, q == (not r)), 1) if t)


def check(deny_r=False):
    left = {1, 2, 3, 4}
    for p, q, r in product((True, False), repeat=3):
        if not (not (p and not q) or q or r != deny_r):
            left &= {i for i, t in enumerate((q >= p, (not r) >= p, p and q, q != r), 1) if t}
    return ', '.join(map(str, sorted(left)))
