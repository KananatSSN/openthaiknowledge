"""ข้อ 3 — (1) one of two holds and the first does not; (2) the "if" is read backwards.

``check`` searches the truth tables."""
from itertools import product

PARAMS = {'given': 'then'}                      # what premise 2 of (2) affirms
ANSWER = '(1)'
VARIANTS = [{'given': 'if'}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(given='then'):
    return _label(True, given == 'if')


def check(given='then'):
    rows = list(product((True, False), repeat=2))
    one = all(q for p, q in rows if (p or q) and not p)
    if given == 'then':
        two = all(p for p, q in rows if (not p or q) and q)
    else:
        two = all(q for p, q in rows if (not p or q) and p)
    return _label(one, two)
