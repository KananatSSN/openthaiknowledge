"""ข้อ 32 — (1) is a tautology; in (2) a true q makes p → q true and ~(r ∨ q) false, so q must be false: both hold.

``check`` goes through the truth table; swap turns the first consequent into (q ∨ r) → (p ∨ r)."""
from itertools import product

PARAMS = {'swap': False}
ANSWER = '1, 2'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    # swapped: p false, q true, r false makes it false
    return '2' if swap else '1, 2'


def check(swap=False):
    def imp(a, b):
        return not a or b
    rows = list(product((True, False), repeat=3))
    one = all(imp(imp(p, q), imp(q or r, p or r) if swap else imp(p or r, q or r)) for p, q, r in rows)
    two = all(not q for p, q, r in rows if imp(imp(p, q), not (r or q)))
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
