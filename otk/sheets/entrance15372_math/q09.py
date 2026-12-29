"""ข้อ 9 — p ∨ ~q ∨ (r ∨ p) = p ∨ ~q ∨ r.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'bar': True}                          # the ~ on the first p
ANSWER = '2'
VARIANTS = [{'bar': False}]


def solve(bar=True):
    # p → (q → (r ∨ p)) is always true
    return '2' if bar else 'ไม่มี'


def check(bar=True):
    rows = list(product((True, False), repeat=3))
    goal = [(p == bar) or not q or r or p for p, q, r in rows]
    options = (lambda p, q, r: not p or q or r, lambda p, q, r: p or not q or r, lambda p, q, r: p or q or not r,
               lambda p, q, r: p or not q or not r)
    return ', '.join(str(i) for i, o in enumerate(options, 1) if [o(*v) for v in rows] == goal) or 'ไม่มี'
