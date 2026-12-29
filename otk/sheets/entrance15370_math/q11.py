"""ข้อ 11 — (1) p false, q and r true fits the premises; (2) r is false, so p ∧ q is false and q goes.

``check`` searches the truth tables."""
from itertools import product

PARAMS = {'end': True}                          # (1) ends in p; False: in ~p
ANSWER = '(2)'
VARIANTS = [{'end': False}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(end=True):
    return _label(not end, True)


def check(end=True):
    rows = list(product((True, False), repeat=4))
    one = all(p == end for p, q, r, s in rows if (not p or (not q or not r)) and q and r)
    two = all(not q for p, q, r, s in rows if (not (p and q) or r) and not (r or s) and p)
    return _label(one, two)
