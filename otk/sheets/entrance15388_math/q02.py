"""ข้อ 2 — (1) p always false and q always true breaks it; (2) the denial is ∃x[x < 6] ∧ ∃x[x ≤ 8].

``check`` tries statement forms and small universes."""
from itertools import combinations, product

PARAMS = {'flip': False, 'some': False}         # ~p ∨ q in (1); ∃x[x < 6] in (2)
ANSWER = 'ไม่มี'
VARIANTS = [{'flip': True}, {'some': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(flip=False, some=False):
    return _label(flip, some)


def check(flip=False, some=False):
    forms = list(product((True, False), repeat=4))          # truth tables of two letters
    one = all(all(((not p or q) if flip else (p or not q)) for p, q in zip(P, Q))
              for P in forms for Q in forms if all(not p or q for p, q in zip(P, Q)))
    two = True
    for k in (1, 2, 3, 4):
        for U in combinations((5, 7, 8, 9), k):
            denial = not (not any(x < 6 for x in U) or all(x > 8 for x in U))
            first = any(x < 6 for x in U) if some else all(x >= 6 for x in U)
            two = two and denial == (first and any(x <= 8 for x in U))
    return _label(one, two)
