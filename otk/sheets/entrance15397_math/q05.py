"""ข้อ 5 — With p and r false, p → (q → r) is true and (p → q) → r is false.

``check`` fills the truth tables."""
from itertools import product

PARAMS = {'inner': 'imp'}                       # statement 3 ends in (p → q) → r, or (p ∧ q) → r
ANSWER = '3'
VARIANTS = [{'inner': 'and'}]


def solve(inner='imp'):
    return '3' if inner == 'imp' else 'ไม่มี'


def check(inner='imp'):
    def imp(a, b):
        return not a or b
    rules = (lambda p, q, r: imp(imp(p and q, r) and imp(p, q), imp(p, r)), lambda p, q, r: imp(imp(p, q) and imp(q, r), imp(p, r)),
             lambda p, q, r: imp(p, imp(q, r)) == imp(imp(p, q) if inner == 'imp' else p and q, r),
             lambda p, q, r: (p == (q == r)) == ((p == q) == r))
    T = list(product((True, False), repeat=3))
    return ', '.join(str(i) for i, f in enumerate(rules, 1) if not all(f(*v) for v in T)) or 'ไม่มี'
