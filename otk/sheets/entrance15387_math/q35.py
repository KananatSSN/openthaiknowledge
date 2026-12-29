"""ข้อ 35 — (1) p false, q true and r false breaks it; (2) x = 0 breaks it.

``check`` searches for the cases that break them."""
from itertools import product

PARAMS = {'arrow': '<->', 'loose': False}       # (2) with −x ≤ 0 when loose
ANSWER = 'ไม่มี'
VARIANTS = [{'arrow': '->'}, {'loose': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(arrow='<->', loose=False):
    return _label(arrow == '->', loose)


def check(arrow='<->', loose=False):
    one = True
    for p, q, r in product((True, False), repeat=3):
        a, b = (not p or q) and (not q or r), not p or r
        one = one and (a == b if arrow == '<->' else (not a or b))
    two = all(-x < 0 or (loose and x == 0) for x in (k / 4 for k in range(-40, 41)) if not x < 0)
    return _label(one, two)
