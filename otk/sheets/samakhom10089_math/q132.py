"""ข้อ 132 — A ∩ P(A) = {{a}, {{a}}}, and {a} ∈ {{a}}: only option 3.

``check`` builds the sets with a as a plain string; deep = False leaves {{a}} out of A."""
from itertools import combinations

PARAMS = {'deep': True}
ANSWER = '3'
VARIANTS = [{'deep': False}]


def solve(deep=True):
    # without {{a}} the intersection is {{a}}, whose one member is a subset of itself and not a member of itself
    return '3' if deep else '4'


def check(deep=True):
    one = frozenset({'a'})
    A = {'a', one} | ({frozenset({one})} if deep else set())
    P = {frozenset(c) for k in range(len(A) + 1) for c in combinations(A, k)}
    U = A & P
    good = (A <= P, not U, any(x in y for x in U for y in U), all(x in y or x <= y for x in U for y in U))
    return ', '.join(k for k, ok in zip('1234', good) if ok)
