"""ข้อ 3 — p is true, r false and then q false: p ∨ r is true and the other four are false.

The parameters say which of q and r is negated in the given statement. ``check`` searches the truth table."""
from itertools import product

PARAMS = {'neg_q': True, 'neg_r': True}
ANSWER = 'p ∨ r'
VARIANTS = [{'neg_q': False, 'neg_r': False}]
OPTIONS = {'p ∧ q': lambda p, q, r: p and q, 'p ∨ r': lambda p, q, r: p or r, 'q ∨ r': lambda p, q, r: q or r,
           '∼q → r': lambda p, q, r: q or r, '(p ↔ r) ∨ q': lambda p, q, r: p == r or q}


def odd_one(row):
    values = {o: bool(f(*row)) for o, f in OPTIONS.items()}
    odd = [o for o, v in values.items() if list(values.values()).count(v) == 1]
    return odd[0] if odd else 'ไม่มี'


def solve(neg_q=True, neg_r=True):
    return odd_one((True, not neg_q, not neg_r))


def check(neg_q=True, neg_r=True):
    rows = [(p, q, r) for p, q, r in product((True, False), repeat=3)
            if (not p or q != neg_q) and p and r != neg_r]
    row, = rows
    return odd_one(row)
