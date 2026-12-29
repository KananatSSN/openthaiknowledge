"""ข้อ 5 — (1) ~s gives ~q and ~p; (2) the two sentences say the same.

``check`` searches the truth tables."""
from itertools import product

PARAMS = {'end': 's'}                            # (1) ends in ~p ∨ s or ~p ∧ s
ANSWER = '(1), (2)'
VARIANTS = [{'end': 'both'}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(end='s'):
    return _label(end == 's', True)              # s itself is false


def check(end='s'):
    rows = list(product((True, False), repeat=4))
    one = all((not p or s) if end == 's' else (not p and s) for p, q, r, s in rows if (not p or q) and (not q or s) and not s)
    two = all(not p or r or s for p, q, r, s in rows if not p or (r or s))
    return _label(one, two)
