"""ข้อ 12 — r is false, so p is false and q true: only p → q is true.

``check`` searches the truth table."""
from itertools import product

PARAMS = {'ask': True}
ANSWER = '1'
VARIANTS = [{'ask': False}]


def solve(ask=True):
    p, q, r = False, True, False
    return ', '.join(str(i) for i, v in enumerate((p <= q, q == r, p | r, p > q), 1) if v == ask)


def check(ask=True):
    left = {1, 2, 3, 4}
    for p, q, r in product((True, False), repeat=3):
        if (p or q) and (not p or r) and not r:
            left &= {i for i, v in enumerate((not p or q, q == r, p or r, p and not q), 1) if bool(v) == ask}
    return ', '.join(map(str, sorted(left)))
