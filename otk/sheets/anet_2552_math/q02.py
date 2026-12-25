"""ข้อ 2 — ก: only p false, q true, r false fits, and then q → (p ∨ r) is false. ข: all false makes the premises true and q ∨ r false.

``first`` and ``second`` name the two conclusions. The answer is (ก, ข). ``solve`` uses the deciding rows; ``check`` uses truth tables."""
from itertools import product

PARAMS = {'first': 'q -> p or r', 'second': 'q or r'}
ANSWER = (False, False)
VARIANTS = [{'first': 'not r'}, {'second': 'p -> q'}, {'first': 'not r', 'second': 'p -> q'}]
FORMS = {'q -> p or r': lambda p, q, r: not q or p or r, 'not r': lambda p, q, r: not r, 'q or r': lambda p, q, r: q or r,
         'p -> q': lambda p, q, r: not p or q}


def solve(first, second):
    # rows allowed by the premises of ข: q true and r false, or p, q false
    return bool(FORMS[first](False, True, False)), all(FORMS[second](*v) for v in ((0, 1, 0), (1, 1, 0), (0, 0, 0), (0, 0, 1)))


def check(first, second):
    to = lambda a, b: not a or b
    rows = list(product((True, False), repeat=3))
    a = all(FORMS[first](p, q, r) for p, q, r in rows if to(p, q and r) and not to(p or q, r))
    b = all(FORMS[second](p, q, r) for p, q, r in rows if (not p or q) and to(p or q, not r) and to(p, not r))
    return a, b
