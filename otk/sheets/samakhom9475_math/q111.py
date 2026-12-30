"""ข้อ 111 — In (1) p ∧ q is false, so r is true; in (2) detachment twice gives r: both are valid.

``check`` uses truth tables; same = True makes the first premise p ↔ q."""
from itertools import product

PARAMS = {'same': False}
ANSWER = '1, 2'
VARIANTS = [{'same': True}]


def solve(same=False):
    # p, q true and r false then satisfies the premises of (1)
    return '2' if same else '1, 2'


def check(same=False):
    one = two = True
    for p, q, r in product((True, False), repeat=3):
        if (p == q if same else p != q) and (r or (p and q)):
            one &= not p or r
        if p and q and (not p or not q or r):
            two &= r
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
