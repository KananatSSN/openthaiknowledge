"""ข้อ 4 — q and s are false; p → q makes p false, so r is true and r → s is false.

``check`` tries every case that fits."""
from itertools import product

PARAMS = {'second': True}                       # the value of p → q
ANSWER = '3'
VARIANTS = [{'second': False}]


def solve(second=True):
    return '3' if second else '1'               # with p → q false only p is certain to be true


def check(second=True):
    def imp(a, b):
        return not a or b
    C = [(p, q, r, s) for p, q, r, s in product((True, False), repeat=4) if not imp(p or r, q or s) and imp(p, q) == second]
    t = (lambda p, q, r, s: imp(p, s), lambda p, q, r, s: imp(q, s), lambda p, q, r, s: imp(r, s),
         lambda p, q, r, s: imp(q, r), lambda p, q, r, s: imp(s, r))
    return ', '.join(str(i) for i, f in enumerate(t, 1) if not any(f(*c) for c in C))
