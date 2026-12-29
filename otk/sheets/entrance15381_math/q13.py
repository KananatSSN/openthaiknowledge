"""ข้อ 13 — denying p ↔ q means the two differ, which is p ↔ ~q.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'ask': True}
ANSWER = '2'
VARIANTS = [{'ask': False}]


def solve(ask=True):
    # true rows of each side, out of TT, TF, FT, FF
    left = ({'TF', 'FT'}, {'TF', 'FT'}, {'TT', 'FT', 'FF'}, {'TT', 'FT', 'FF'})
    right = ({'TT', 'FF'}, {'TF', 'FT'}, {'TF'}, {'TT', 'TF', 'FF'})
    return ', '.join(str(i) for i, (a, b) in enumerate(zip(left, right), 1) if (a == b) == ask)


def check(ask=True):
    pairs = ((lambda p, q: p != q, lambda p, q: (not p) == (not q)), (lambda p, q: p != q, lambda p, q: p == (not q)),
             (lambda p, q: not p or q, lambda p, q: p and not q), (lambda p, q: not p or q, lambda p, q: p or not q))
    rows = list(product((True, False), repeat=2))
    return ', '.join(str(i) for i, (a, b) in enumerate(pairs, 1) if all(bool(a(*r)) == bool(b(*r)) for r in rows) == ask)
