"""ข้อ 13 — p must be false and q true, which makes q → (p ∧ q) false.

``check`` searches the truth table."""
from itertools import product

PARAMS = {'ask': False}
ANSWER = '4'
VARIANTS = [{'ask': True}]


def solve(ask=False):
    p, q = False, True
    values = (not p or q or p, not q or p or q, not p or q, not q or p)
    return ', '.join(str(i) for i, v in enumerate(values, 1) if v == ask)


def check(ask=False):
    left = {1, 2, 3, 4}
    for p, q in product((True, False), repeat=2):
        if (not p or q) and p == (not q):
            values = ((not p) or (p or q), (not q) or (p or q), (not p) or (p and q), (not q) or (p and q))
            left &= {i for i, v in enumerate(values, 1) if bool(v) == ask}
    return ', '.join(map(str, sorted(left)))
