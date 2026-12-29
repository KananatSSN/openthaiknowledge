"""ข้อ 20 — p → q is ~p ∨ q. The others fail, for example at p = T, q = T in 1, p = T, q = r = F in 3 and 4.

``check`` goes through the truth tables."""
from itertools import product

PARAMS = {'joint': 'and'}                       # (p ∧ q) → r on the right of 4, or (p ∨ q) → r
ANSWER = '2'
VARIANTS = [{'joint': 'or'}]


def solve(joint='and'):
    return '2' if joint == 'and' else '2, 4'


def check(joint='and'):
    def imp(a, b):
        return not a or b
    t = (lambda p, q, r: imp(imp(p, q), not p and not q), lambda p, q, r: imp(p, q) == (not p or q),
         lambda p, q, r: (not (p or q or r)) == (not (p and q) and not r),
         lambda p, q, r: (imp(p, r) and imp(q, r)) == imp((p and q) if joint == 'and' else (p or q), r),
         lambda p, q, r: imp(imp(p, q) or imp(p, r), imp(p, q and r)))
    return ', '.join(str(i) for i, f in enumerate(t, 1) if all(f(*v) for v in product((True, False), repeat=3)))
