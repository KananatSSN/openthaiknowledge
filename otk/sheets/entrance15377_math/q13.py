"""ข้อ 13 — (~p ∨ r) ∧ (~q ∨ r) ≡ (~p ∧ ~q) ∨ r by the distributive law.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'join': 'and'}
ANSWER = '1'
VARIANTS = [{'join': 'or'}]


def solve(join='and'):
    # with "or" it is ~p ∨ ~q ∨ r, that is (p ∧ q) → r
    return {'and': '1', 'or': '3'}[join]


def check(join='and'):
    options = (lambda p, q, r: (not p and not q) or r, lambda p, q, r: (not p or not q) and r,
               lambda p, q, r: not (p and q) or r, lambda p, q, r: not (not p or q) or r)

    def given(p, q, r):
        a, b = not p or r, not q or r
        return (a and b) if join == 'and' else (a or b)
    rows = list(product((True, False), repeat=3))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if all(bool(o(*w)) == bool(given(*w)) for w in rows))
