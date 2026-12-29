"""ข้อ 8 — p → (q → r) is ~p ∨ ~q ∨ r; ข is p ∨ ~q ∨ r.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'bar': True}                          # the ~ on p in ข
ANSWER = 'ก'
VARIANTS = [{'bar': False}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(bar=True):
    return _label(True, not bar)


def check(bar=True):
    rows = list(product((True, False), repeat=3))
    goal = [not p or (not q or r) for p, q, r in rows]
    a = [not (p and q) or r for p, q, r in rows]
    b = [not ((p != bar) and q) or r for p, q, r in rows]
    return _label(goal == a, goal == b)
