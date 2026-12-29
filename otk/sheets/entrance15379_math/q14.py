"""ข้อ 14 — ก q → r is true when q is false; ข the denial is (~p ∨ q) ∧ ~r, which spreads out as given.

``check`` goes through the truth table."""
from itertools import product

PARAMS = {'q': False, 'join': 'or'}
ANSWER = 'ก, ข'
VARIANTS = [{'q': True}, {'join': 'and'}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(q=False, join='or'):
    return _label(not q, join == 'or')


def check(q=False, join='or'):
    rows = list(product((True, False), repeat=3))
    first = all(not p or not b or r for p, b, r in rows if b == q)
    parts = [(not p and not r, not r and b) for p, b, r in rows]
    said = [x or y if join == 'or' else x and y for x, y in parts]
    return _label(first, said == [not (not (not p or b) or r) for p, b, r in rows])
