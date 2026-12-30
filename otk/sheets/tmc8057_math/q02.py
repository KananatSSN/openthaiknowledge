"""ข้อ 2 — p ∧ q is false, r is true and s is false, so (~p ∨ ~q) ↔ r is true.

``check`` runs through all truth values; false = False takes the cases where the formula is true."""
from itertools import product

PARAMS = {'false': True}
ANSWER = '3'
VARIANTS = [{'false': False}]


def solve(false=True):
    # when the formula is true no option holds in every remaining case
    return '3' if false else 'ไม่มี'


def check(false=True):
    good = [True] * 5
    for p, q, r, s in product((True, False), repeat=4):
        value = (p and q) or (not r or s)
        if value == false:
            continue
        rows = ((p or r) == s, (q and s) == r, (not p or not q) == r, s or (not p and not q), not r or (not p and q))
        good = [a and b for a, b in zip(good, rows)]
    return ', '.join(str(k) for k, ok in enumerate(good, 1) if ok) or 'ไม่มี'
