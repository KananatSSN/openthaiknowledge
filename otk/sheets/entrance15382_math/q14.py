"""ข้อ 14 — p → (p ∧ q) is false only when p is true and q false, just like p → q.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'swap': False}                        # True: ข is ~p ∨ q
ANSWER = '1'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    # the one row that makes each statement false
    a, b, c = 'TF', 'TF' if swap else 'FT', 'TF'
    same = (a == c, b == c, a == b)
    return ', '.join(str(i) for i, v in enumerate((*same, not any(same)), 1) if v)


def check(swap=False):
    rows = list(product((True, False), repeat=2))
    a = [not p or q for p, q in rows]
    b = [(not p or q) if swap else (p or not q) for p, q in rows]
    c = [not p or (p and q) for p, q in rows]
    truth = (a == c, b == c, a == b, a != b and b != c and a != c)
    return ', '.join(str(i) for i, v in enumerate(truth, 1) if v)
