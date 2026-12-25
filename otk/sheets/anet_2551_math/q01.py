"""ข้อ 1 — ก: the two false sentences force p true and q, r, s false, so (p ∨ q) → (r ∨ s) is false. ข: q is true, so p is true: valid.

``first`` and ``second`` name the conclusions. The answer is (ก, ข). ``solve`` uses the one row each side allows; ``check`` uses truth
tables."""
from itertools import product

PARAMS = {'first': 'p or q -> r or s', 'second': 's -> p'}
ANSWER = (False, True)
VARIANTS = [{'first': 'q -> r'}, {'second': 'p -> r'}, {'first': 'q -> r', 'second': 'p -> r'}]
FORMS = {'p or q -> r or s': lambda p, q, r, s: not (p or q) or r or s, 'q -> r': lambda p, q, r, s: not q or r,
         's -> p': lambda p, q, r, s: not s or p, 'p -> r': lambda p, q, r, s: not p or r}


def solve(first, second):
    return bool(FORMS[first](True, False, False, False)), bool(FORMS[second](True, True, False, True))


def check(first, second):
    to = lambda a, b: not a or b
    rows = list(product((True, False), repeat=4))
    a = all(FORMS[first](p, q, r, s) for p, q, r, s in rows if not to(p or q, r) and not to(to(q, r), s))
    b = all(FORMS[second](p, q, r, s) for p, q, r, s in rows if to(not p, not (q or r)) and q and s and not r)
    return a, b
