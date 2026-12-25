"""ข้อ 3 — (ก): when r is true, p ⇒ (q ∧ r) true gives p ⇒ q, and ∼p ⇒ r holds: true. (ข): −1 ≤ x ≤ 3, and 3ˣ = 3 at x = 1 works:
true.

(ข) reads 3ˣ + ``c`` = 3^(3 − x), and p ⇒ (q ∧ r) has the value ``given``. The answer is (ก, ข). ``check`` uses a sign change."""
from itertools import product
from math import log, sqrt

PARAMS = {'c': 6, 'given': True}
ANSWER = (True, True)
VARIANTS = [{'c': 100}, {'given': False}, {'c': -30, 'given': False}]


def solve(c, given):
    imp = lambda u, v: not u or v
    first = all(imp(r, imp(p, q) and imp(not p, r)) for p, q, r in product((True, False), repeat=3)
                if imp(p, q and r) == given)
    x = log((-c + sqrt(c * c + 108)) / 2, 3)              # t² + ct − 27 = 0
    return first, -1 <= x <= 3


def check(c, given):
    first = True
    for p, q, r in product((0, 1), repeat=3):
        if max(1 - p, min(q, r)) == given:
            first &= max(1 - r, min(max(1 - p, q), max(p, r))) == 1
    g = lambda x: 3 ** x + c - 3 ** (3 - x)               # increasing
    return first, g(-1) <= 0 <= g(3)
