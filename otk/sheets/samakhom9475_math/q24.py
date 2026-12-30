"""ข้อ 24 — The given form is true whenever A and B are; only option 3, T ↔ T, is always true as well.

``check`` runs through C, D and E; b is the value of B."""
from itertools import product

PARAMS = {'b': True}
ANSWER = '3'
VARIANTS = [{'b': False}]


def solve(b=True):
    # with B false option 1 has a false left side; option 3 then depends on D and E
    return '3' if b else '1'


def check(b=True):
    def imp(p, q):
        return not p or q
    A, B = True, b
    good = set('1234')
    for C, D, E in product((True, False), repeat=3):
        value = (imp(C, A) and imp(not A, not B)) or E
        forms = {'1': imp(A and B, C or D), '2': (E or D) == (A or not C), '3': (A or not E) == (E or not D or B),
                 '4': imp(A and C, B and E)}
        good = {k for k in good if forms[k] == value}
    return ', '.join(sorted(good))
