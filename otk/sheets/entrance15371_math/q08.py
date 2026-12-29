"""ข้อ 8 — (1) p, r true and t false fits the premises; (2) p and s force ~q.

``check`` searches the truth tables."""
from itertools import product

PARAMS = {'end': True}                          # (2) ends in q; False: in ~q
ANSWER = 'ไม่มี'
VARIANTS = [{'end': False}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(end=True):
    return _label(False, not end)


def check(end=True):
    one = all(not r or t for p, q, r, t in product((True, False), repeat=4)
              if (not p or not q or r) and p and (t or q))
    two = all(q == end for p, q, s in product((True, False), repeat=3) if (not p or not q or not s) and p and s)
    return _label(one, two)
