"""ข้อ 11 — r → ~s denies r ∧ s, so p ∨ q is false: ~p ∧ ~q.

``check`` keeps the options true in every row where the premises hold."""
from itertools import product

PARAMS = {'ask': True}
ANSWER = '3'
VARIANTS = [{'ask': False}]


def solve(ask=True):
    p = q = False
    return ', '.join(str(i) for i, v in enumerate((p, q, not p and not q, not p and q), 1) if v == ask)


def check(ask=True):
    left = {1, 2, 3, 4}
    for p, q, r, s in product((True, False), repeat=4):
        if (not (p or q) or (r and s)) and (not r or not s):
            left &= {i for i, v in enumerate((p, q, not p and not q, not p and q), 1) if v == ask}
    return ', '.join(map(str, sorted(left)))
