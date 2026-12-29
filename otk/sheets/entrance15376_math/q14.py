"""ข้อ 14 — (p ∨ q) → r ≡ (~p ∧ ~q) ∨ r ≡ (p → r) ∧ (q → r).

``check`` compares truth tables."""
from itertools import product

PARAMS = {'join': 'or'}
ANSWER = '4'
VARIANTS = [{'join': 'and'}]


def solve(join='or'):
    # (p ∧ q) → r would be both ~(p ∧ q) ∨ r and (p → r) ∨ (q → r)
    return {'or': '4', 'and': '2, 3'}[join]


def check(join='or'):
    options = (lambda p, q, r: (p or q) and not r, lambda p, q, r: not (p and q) or r,
               lambda p, q, r: (not p or r) or (not q or r), lambda p, q, r: (not p or r) and (not q or r))
    rows = list(product((True, False), repeat=3))

    def given(p, q, r):
        return not ((p or q) if join == 'or' else (p and q)) or r
    return ', '.join(str(i) for i, o in enumerate(options, 1) if all(bool(o(*w)) == bool(given(*w)) for w in rows))
