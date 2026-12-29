"""ข้อ 17 — (ก) r, s are false, p true and q → r true, so q is false and (p ∧ q) → s is true; (ข) is the correct negation.

``given`` is the truth value of the proposition in (ก) that is asked about. The answer lists the true statements.
``check`` uses truth tables, for (ข) over a universe of two."""
from itertools import product

PARAMS = {'given': False}
ANSWER = 'ข'
VARIANTS = [{'given': True}]


def solve(given=False):
    p, q, s = True, False, False
    return 'ก, ข' if ((not (p and q)) or s) == given else 'ข'


def check(given=False):
    def imp(a, b):
        return not a or b
    rows = [(p, q, s) for p, q, r, s in product((False, True), repeat=4) if not imp(p and imp(q, r), r or s)]
    first = all(imp(p and q, s) == given for p, q, s in rows)
    second = all((not all(any(t[2 * x + y] and t[4 + 2 * x + y] for y in (0, 1)) for x in (0, 1)))
                 == any(all(imp(t[2 * x + y], not t[4 + 2 * x + y]) for y in (0, 1)) for x in (0, 1))
                 for t in product((False, True), repeat=8))
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'
