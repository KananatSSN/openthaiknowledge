"""ข้อ 18 — The negation ∃x∀y∃z[y ≤ x ∨ ~P] is true, so 1 is right; choosing x ≥ y makes the brackets in 2 and 3 true, so 2 is right and 3 is wrong.

``check`` tries every P(y, z) on a universe of three numbers for which the given statement is false; claim is the
truth value claimed in 3."""
from itertools import product

PARAMS = {'claim': False}
ANSWER = '1, 2'
VARIANTS = [{'claim': True}]


def solve(claim=False):
    return '1, 2, 3' if claim else '1, 2'


def check(claim=False):
    U = range(3)
    good = [True] * 3
    for bits in product((True, False), repeat=9):
        P = {(y, z): bits[3 * y + z] for y in U for z in U}
        if all(any(all(y > x and P[y, z] for z in U) for y in U) for x in U):
            continue
        third = any(all(any(y <= x or not P[y, z] for x in U) for y in U) for z in U)
        rows = (any(not P[y, z] or y <= x for x in U for y in U for z in U), all(any(y <= x or P[y, z] for x in U for z in U) for y in U),
                third == claim)
        good = [a and b for a, b in zip(good, rows)]
    return ', '.join(k for k, ok in zip('123', good) if ok)
