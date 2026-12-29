"""ข้อ 4 — p is true and q ↔ ∼r is false, so q and r agree and p ∧ (q ↔ r) is true.

``neg`` is the ∼ in the given statement. The answer lists the options that must be true.
``check`` lists the rows that fit."""
from itertools import product

PARAMS = {'neg': True}
ANSWER = 'p ∧ (q ↔ r)'
VARIANTS = [{'neg': False}]
OPTIONS = {
    '∼p ∨ (q ∧ ∼r)': lambda p, q, r: not p or (q and not r),
    'p ↔ (∼q ∧ r)': lambda p, q, r: p == (not q and r),
    '(∼r → p) ∧ q': lambda p, q, r: (r or p) and q,
    '(∼q ↔ p) ∧ r': lambda p, q, r: (not q) == p and r,
    'p ∧ (q ↔ r)': lambda p, q, r: p and q == r,
}


def solve(neg=True):
    rows = [(True, q, q if neg else not q) for q in (True, False)]
    return ', '.join(o for o, f in OPTIONS.items() if all(f(*row) for row in rows)) or 'ไม่มี'


def check(neg=True):
    left = set(OPTIONS)
    for p, q, r in product((True, False), repeat=3):
        given = not p or (q == (r != neg))
        if not given:
            left -= {o for o in left if not OPTIONS[o](p, q, r)}
    return ', '.join(o for o in OPTIONS if o in left) or 'ไม่มี'
