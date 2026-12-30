"""ข้อ 3 — p → q is equivalent to ~q → ~p and to ~p ∨ q: statements 1 and 3.

``check`` compares truth tables; back = True starts from q → p."""
from itertools import product

PARAMS = {'back': False}
ANSWER = '1, 3'
VARIANTS = [{'back': True}]


def solve(back=False):
    return '2, 4' if back else '1, 3'


def check(back=False):
    cases = list(product((True, False), repeat=2))
    first = [(not q or p) if back else (not p or q) for p, q in cases]
    forms = (lambda p, q: q or not p, lambda p, q: p or not q, lambda p, q: not p or q, lambda p, q: p or not q)
    return ', '.join(str(k) for k, f in enumerate(forms, 1) if [f(p, q) for p, q in cases] == first)
