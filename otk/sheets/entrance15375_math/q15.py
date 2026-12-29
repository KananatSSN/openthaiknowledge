"""ข้อ 15 — (ก) p, q are true and r false, so q ∧ ~r is true and the last proposition is false; (ข) r, p are true and q false, so both are true.

``given`` is the truth value claimed in (ก). The answer lists the true statements. ``check`` uses truth tables."""
from itertools import product

PARAMS = {'given': True}
ANSWER = 'ข'
VARIANTS = [{'given': False}]


def solve(given=True):
    p, q, r = True, True, False
    first = ((not (p or q)) or not (q and not r)) == given
    p, q, r = True, False, True
    second = (not q and (not p or r)) == p
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'


def check(given=True):
    def imp(a, b):
        return not a or b
    first = second = True
    for p, q, r in product((False, True), repeat=3):
        if not imp(p, not q) and not (q and r):
            first = first and imp(p or q, not (q and not r)) == given
        if not imp(p == r, q or not r):
            second = second and (not q and (not p or r)) == p
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'
