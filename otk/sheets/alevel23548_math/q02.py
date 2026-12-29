"""ข้อ 2 — ก and ข hold by De Morgan; in ค the premise holds on (1, 2) but x = 1 breaks the conclusion: ก, ข.

``check`` uses truth tables and a grid on [1, top]; ``solve`` works with the solution sets of the three inequalities."""
from fractions import Fraction
from itertools import product

PARAMS = {'top': 5}
ANSWER = 'ก, ข'
VARIANTS = [{'top': 1}]


def solve(top=5):
    # premise: some x in (1, 2) with x ≤ top; conclusion: every x in [1, min(4, top)] lies in (2, 4), false at x = 1
    premise = top > 1
    return ', '.join(k for k, ok in (('ก', True), ('ข', True), ('ค', not premise)) if ok)


def check(top=5):
    def implies(a, b):
        return not a or b
    rows = list(product((True, False), repeat=3))
    first = all((not (not implies(q, not p) or not implies(p, not r))) == (not p or (not q and not r)) for p, q, r in rows)
    second = all(implies(not ((p and r) or q), not p or not r) for p, q, r in rows)
    grid = [Fraction(k, 40) for k in range(40, 40 * top + 1)]
    third = implies(any(x * x + 2 < 3 * x for x in grid), all(implies(x <= 4, abs(x - 3) < 1) for x in grid))
    return ', '.join(k for k, ok in (('ก', first), ('ข', second), ('ค', third)) if ok)
