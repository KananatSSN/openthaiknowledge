"""ข้อ 7 — a may be negative, and √2 + (−√2) = 0: both propositions are false.

``check`` looks for counterexamples, with irrationals r + s√2."""
from itertools import product

PARAMS = {'a_positive': False}
ANSWER = '3'
VARIANTS = [{'a_positive': True}]


def solve(a_positive=False):
    return '1' if a_positive else '3'


def check(a_positive=False):
    V = range(-3, 4)
    p = all(b < c for a, b, c in product(V, V, V) if a * b < a * c and (a > 0 or not a_positive))
    q = all(s + t != 0 for s, t in product(V, V) if s != 0 and t != 0)     # the √2 part of the sum
    t = (p and not q, p and q, not p and not q, not p and q)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
