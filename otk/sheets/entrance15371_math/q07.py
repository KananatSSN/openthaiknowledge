"""ข้อ 7 — the denial is p ∧ q ∧ ~r, which is p ∧ ~(q → r).

``check`` compares truth tables."""
from itertools import product

PARAMS = {'bar': True}                          # the ~ in front
ANSWER = '1'
VARIANTS = [{'bar': False}]


def solve(bar=True):
    return '1' if bar else 'ไม่มี'


def check(bar=True):
    rows = list(product((True, False), repeat=3))
    goal = [(not (p and q) or (not q or r)) != bar for p, q, r in rows]
    options = (lambda p, q, r: p and not (not q or r), lambda p, q, r: not q or (not p and r),
               lambda p, q, r: not (p and q) and (q and r), lambda p, q, r: (p and q) or (q and not r))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if [o(*v) for v in rows] == goal) or 'ไม่มี'
