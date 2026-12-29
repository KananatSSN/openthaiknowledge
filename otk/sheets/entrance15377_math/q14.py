"""ข้อ 14 — ก the negation of p → (~q ∨ r) is p ∧ q ∧ ~r; ข 2x² − 5x ≤ 0 only up to x = 2.5, short of 3.

``check`` uses a truth table and a grid of x."""
from itertools import product

PARAMS = {'top': 3}
ANSWER = 'ก'
VARIANTS = [{'top': 2}, {'top': 2.5}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(top=3):
    return _label(True, top <= 5 / 2)


def check(top=3):
    first = all((p and (q and not r)) == (not (not p or (not q or r))) for p, q, r in product((True, False), repeat=3))
    return _label(first, all(2 * x * x - 5 * x <= 0 for x in (top * i / 1000 for i in range(1, 1000))))
