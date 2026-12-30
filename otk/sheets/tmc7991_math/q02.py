"""ข้อ 2 — p ∨ (~p ∧ q) is p ∨ q, whose negation is ~p ∧ ~q.

``check`` compares truth tables; inner = 'or' writes p ∧ (~p ∨ q)."""
from itertools import product

PARAMS = {'inner': 'and'}
ANSWER = '~p ∧ ~q'
VARIANTS = [{'inner': 'or'}]


def solve(inner='and'):
    return '~p ∧ ~q' if inner == 'and' else '~p ∨ ~q'


def check(inner='and'):
    options = {'~p ∧ ~q': lambda p, q: not p and not q, '~p ∨ ~q': lambda p, q: not p or not q, 'p ∧ q': lambda p, q: p and q,
               'p ↔ q': lambda p, q: p == q}
    cases = list(product((True, False), repeat=2))
    first = [not (p or (not p and q)) if inner == 'and' else not (p and (not p or q)) for p, q in cases]
    return ', '.join(k for k, f in options.items() if [f(*v) for v in cases] == first)
