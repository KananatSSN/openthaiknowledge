"""ข้อ 1 — P is false (B and C can share what A has outside B) and Q is false. ก: F ⇔ F is true. ข: T ⇒ T is true, not false. Only ก.

``extra`` can make P true ('A∩C=∅' added to its condition) or Q true ('C⊂A∩B' as its condition). ``check`` decides P and Q over
all subsets of a small set."""
from itertools import product

PARAMS = {'extra': ''}
ANSWER = 'ก'
VARIANTS = [{'extra': 'A∩C=∅'}, {'extra': 'C⊂A∩B'}, {'extra': 'both'}]


def judge(P, Q):
    imp = lambda u, v: (not u) or v
    first = ((P or Q) and not Q) == P
    second = not imp(imp(P, Q), not P and not Q)
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'


def solve(extra):
    return judge(extra in ('A∩C=∅', 'both'), extra in ('C⊂A∩B', 'both'))


def check(extra):
    P = Q = True
    for a, b, c in product(range(8), repeat=3):          # subsets of a set of 3, as bits
        sub = lambda x, y: x & ~y == 0
        if sub(a | c, b | c) and (extra not in ('A∩C=∅', 'both') or a & c == 0):
            P &= sub(a, b)
        if sub(c, a & b if extra in ('C⊂A∩B', 'both') else a | b):
            Q &= sub(c, a) and sub(c, b)
    return judge(P, Q)
