"""ข้อ 3 — p and q are true, r and s false: only (p ∧ s) ∨ (r ∧ t) is false.

``check`` searches the truth table, t free."""
from itertools import product

PARAMS = {'ask': False}
ANSWER = '3'
VARIANTS = [{'ask': True}]


def solve(ask=False):
    # with r and s false every "and" that has one of them is false
    values = (True, True, False, True)
    return ', '.join(str(i) for i, v in enumerate(values, 1) if v == ask)


def check(ask=False):
    left = {1, 2, 3, 4}
    for p, q, r, s, t in product((True, False), repeat=5):
        if p and q and not (r or s):
            values = ((p and r) == (s and t), not (p and s) or (q or t), (p and s) or (r and t),
                      (not r or p) and (not s or t))
            left &= {i for i, v in enumerate(values, 1) if bool(v) == ask}
    return ', '.join(map(str, sorted(left)))
