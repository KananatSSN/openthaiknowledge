"""ข้อ 12 — ~p ∨ s false gives p true, s false; so p → (q → r) is false: q true, r false, and only p → q is as said.

``check`` goes through the truth table."""
from itertools import product

PARAMS = {'ask': True}
ANSWER = '1'
VARIANTS = [{'ask': False}]
_SAID = (True, True, False, False)


def _imps(p, q, r, s):
    return (not p or q, not q or r, not r or s, not s or p)


def solve(ask=True):
    return ', '.join(str(i) for i, (v, t) in enumerate(zip(_imps(True, True, False, False), _SAID), 1) if (v == t) == ask)


def check(ask=True):
    left = {1, 2, 3, 4}
    for p, q, r, s in product((True, False), repeat=4):
        if (not p or not q or r) == (s and r) and not (not p or s):
            left &= {i for i, (v, t) in enumerate(zip(_imps(p, q, r, s), _SAID), 1) if (v == t) == ask}
    return ', '.join(map(str, sorted(left)))
