"""ข้อ 12 — ก ~q → (~p ∨ q) is q ∨ ~p; with p true it can only be always true when q is. ข the denial is P ∨ ~Q ∨ R, which is Q → (P ∨ R).

``check`` uses truth tables and small worlds."""
from itertools import product

PARAMS = {'q': True, 'swap': False}
ANSWER = 'ก, ข'
VARIANTS = [{'q': False}, {'swap': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(q=True, swap=False):
    # swap: ข says Q → (P ∧ R)
    return _label(q, not swap)


def check(q=True, swap=False):
    left = {v for v in (True, False) if v or (not True or v)}
    same = True
    for world in product(product((True, False), repeat=3), repeat=2):
        some = any(not a and b and not c for a, b, c in world)
        said = all(not b or ((a and c) if swap else (a or c)) for a, b, c in world)
        same = same and said == (not some)
    return _label(left == {q}, same)
