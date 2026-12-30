"""ข้อ 157 — Option 3 is false for p and r true with q false; the other three are always true.

``check`` goes through the truth tables; fix = True replaces ~p ∧ ~q in option 3 by ~p ∨ ~q."""
from itertools import product

PARAMS = {'fix': False}
ANSWER = '3'
VARIANTS = [{'fix': True}]


def solve(fix=False):
    # p ∧ q together with its negation is a tautology
    return 'ไม่มี' if fix else '3'


def check(fix=False):
    def imp(a, b):
        return not a or b
    forms = {'1': lambda p, q, r: imp(imp(p, q), imp(not r, imp(p, q))),
             '2': lambda p, q, r: p or (not p and q) or (not q and r) or not r,
             '3': lambda p, q, r: (p and q) or (q and r) or ((not p or not q) if fix else (not p and not q)),
             '4': lambda p, q, r: imp(imp(p, q) or r, (not p or q) or imp(not r, p))}
    return ', '.join(k for k, f in forms.items() if not all(f(*t) for t in product((True, False), repeat=3))) or 'ไม่มี'
