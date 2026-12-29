"""ข้อ 1 — both together say (p ∨ q) → r, which is ~(p ∨ q) ∨ r.

``check`` compares the truth tables."""
from itertools import product

PARAMS = {'join': 'and'}
ANSWER = '3'
VARIANTS = [{'join': 'or'}]


def solve(join='and'):
    return '3' if join == 'and' else '2'


def check(join='and'):
    rows = list(product((True, False), repeat=3))
    f = all if join == 'and' else any
    goal = [f((not p or r, not q or r)) for p, q, r in rows]
    options = (lambda p, q, r: (p and q) or not r, lambda p, q, r: not (p and q) or r,
               lambda p, q, r: not (p or q) or r, lambda p, q, r: (p or q) or r)
    return ', '.join(str(i) for i, o in enumerate(options, 1) if [bool(o(*x)) for x in rows] == goal)
