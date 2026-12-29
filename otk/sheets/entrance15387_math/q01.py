"""ข้อ 1 — in A and C, out of B and D: (A − B) ∩ (C − D).

``check`` tests the sixteen ways of being in or out."""
from itertools import product

PARAMS = {'outer': 'minus'}
ANSWER = '2'
VARIANTS = [{'outer': 'or'}]


def solve(outer='minus'):
    return '2' if outer == 'minus' else 'ไม่มี'


def check(outer='minus'):
    rows = list(product((True, False), repeat=4))
    goal = [(a and c) and not (b or d) if outer == 'minus' else (a and c) or (b or d) for a, b, c, d in rows]
    options = (lambda a, b, c, d: (a and not b) and (d and not c), lambda a, b, c, d: (a and not b) and (c and not d),
               lambda a, b, c, d: (a and not b) or (d and not c), lambda a, b, c, d: (a and not b) or (c and not d))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if [o(*r) for r in rows] == goal) or 'ไม่มี'
