"""ข้อ 16 — (ก) the falsity gives X false and A false, but Y is free, so (A ∨ Y) → X need not be true; (ข) −x² > x means −1 < x < 0.

``lo`` is the lower end of the interval in (ข). The answer lists the true statements. ``check`` uses a truth table and a grid."""
from itertools import product

PARAMS = {'lo': -1}
ANSWER = 'ข'
VARIANTS = [{'lo': -2}]


def solve(lo=-1):
    # X false, A → (X ∧ Y) true, so A is false; with Y true the second proposition is false
    return 'ข' if lo >= -1 else 'ไม่มี'


def check(lo=-1):
    rows = [(a, x, y) for a, x, y in product((False, True), repeat=3) if ((not a) or (x and y)) and not x]
    first = all((not (a or y)) or x for a, x, y in rows)
    second = all(-t * t > t for t in (lo * i / 1000 for i in range(1, 1000)))
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'
