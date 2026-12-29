"""ข้อ 9 — ~p ↔ ~q has the same table as p ↔ q, so 3 is always false. The others are always true.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'third': 'same'}                      # ~(p ↔ q) ↔ (~p ↔ ~q), or ↔ (~p ↔ q)
ANSWER = '3'
VARIANTS = [{'third': 'other'}]


def solve(third='same'):
    return '3' if third == 'same' else 'ไม่มี'


def check(third='same'):
    def imp(a, b):
        return not a or b
    t = (lambda p, q: ((p or q) and not p) == (not p and q),
         lambda p, q: imp(not (p or q), p and q) == imp(not (p and q), p or q),
         lambda p, q: (p != q) == ((not p) == (not q if third == 'same' else q)),
         lambda p, q: imp(p and q, p == q), lambda p, q: (not imp(p, q)) == (p and not q))
    return ', '.join(str(i) for i, f in enumerate(t, 1) if not all(f(*v) for v in product((True, False), repeat=2))) or 'ไม่มี'
