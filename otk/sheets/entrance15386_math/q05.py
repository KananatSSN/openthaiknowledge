"""ข้อ 5 — ~(q → p) is q ∧ ~p, so the whole is ~p, and so is option 1.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'bar': True}                          # the ~ on (q → p)
ANSWER = '1'
VARIANTS = [{'bar': False}]


def solve(bar=True):
    return '1' if bar else '2, 3'               # p → (q → p) is always true


def check(bar=True):
    rows = list(product((True, False), repeat=2))
    goal = [not p or ((not q or p) != bar) for p, q in rows]
    options = (lambda p, q: not p or (not p and q), lambda p, q: not p or (p or q), lambda p, q: p or (not p or q),
               lambda p, q: not p or not (p and q))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if [o(*v) for v in rows] == goal)
