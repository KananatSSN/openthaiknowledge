"""ข้อ 3 — A false implication needs ∼p ∧ q and ∼r true and r ↔ s false: p F, q T, r F, s T, so q ∧ s is true.

The parameters say which of p, q, r is negated. ``check`` searches the truth table."""
from itertools import product

PARAMS = {'neg_p': True, 'neg_q': False, 'neg_r': True}
ANSWER = 'q ∧ s'
VARIANTS = [{'neg_p': False}, {'neg_q': True}, {'neg_r': False}]
OPTIONS = {
    '∼p → r': lambda p, q, r, s: p or r,
    'p ∧ r': lambda p, q, r, s: p and r,
    'p ↔ s': lambda p, q, r, s: p == s,
    'q ∧ s': lambda p, q, r, s: q and s,
    'q ↔ r': lambda p, q, r, s: q == r,
}


def solve(neg_p=True, neg_q=False, neg_r=True):
    p, q, r = not neg_p, not neg_q, not neg_r
    return ', '.join(o for o, f in OPTIONS.items() if f(p, q, r, not r))


def check(neg_p=True, neg_q=False, neg_r=True):
    rows = [(p, q, r, s) for p, q, r, s in product((True, False), repeat=4)
            if p != neg_p and q != neg_q and r != neg_r and not (r == s)]
    return ', '.join(o for o, f in OPTIONS.items() if all(f(*row) for row in rows))
