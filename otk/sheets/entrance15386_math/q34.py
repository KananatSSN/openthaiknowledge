"""ข้อ 34 — (1) q holds, so p is false; (2) q, r and s follow in turn.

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
    one = all(p == end for p, q, r, s in rows if (not p or not q) and (q or r) and not r)
    two = all(s for p, q, r, s in rows if p and q and (not q or r) and (not r or s))
    return _label(one, two)
