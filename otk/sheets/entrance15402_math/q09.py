"""ข้อ 9 — q ∧ T is q, q ∧ F is F, and q ∨ F is q. The pairs in 1 and 2 are equivalent; (p ∧ q) → r is ~r → (~p ∨ ~q).

``check`` compares truth tables."""
from itertools import product

PARAMS = {'joint': 'and'}                       # ~r → (~p ∧ ~q) in 4, or ∨
ANSWER = '3'
VARIANTS = [{'joint': 'or'}]


def solve(joint='and'):
    return '3' if joint == 'and' else '3, 4'


def check(joint='and'):
    def imp(a, b):
        return not a or b
    C = list(product((True, False), repeat=3))

    def same(f, g):
        return all(f(*c) == g(*c) for c in C)
    t = (not same(lambda p, q, r: r or (p and not q), lambda p, q, r: (not imp(p, q)) or r),
         not same(lambda p, q, r: (not p or q) or r, lambda p, q, r: imp(p, q) or r),
         same(lambda p, q, r: (q and (r or not r)) or (q and (q and not q)), lambda p, q, r: q),
         same(lambda p, q, r: imp(p and q, r), lambda p, q, r: imp(not r, (not p and not q) if joint == 'and' else (not p or not q))),
         same(lambda p, q, r: imp(p and q, r), lambda p, q, r: not r or (p and q)))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
