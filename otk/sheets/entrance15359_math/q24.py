"""ข้อ 24 — (p ∧ s) → r is false, so p, s are true and r is false; then p → ~q must be true, so q is false. Only p → q is false.

``second`` is the truth value of (p → ~q) ∨ r. The answer lists the false choices. ``check`` goes through the truth table."""
from itertools import product

PARAMS = {'second': True}
ANSWER = '1'
VARIANTS = [{'second': False}]


def solve(second=True):
    p, s, r = True, True, False
    q = not second                      # (p → ~q) ∨ r is as given (true) or false
    values = [(not p) or q, (not q) or r, (not r) or s, (not s) or p]
    return ', '.join(str(i) for i, v in enumerate(values, 1) if not v)


def check(second=True):
    def imp(a, b):
        return b if a else True
    rows = [(p, q, r, s) for p, q, r, s in product((False, True), repeat=4)
            if (imp(p, not q) or r) == second and (q or s) and not imp(p and s, r)]
    assert rows
    tests = (lambda p, q, r, s: imp(p, q), lambda p, q, r, s: imp(q, r),
             lambda p, q, r, s: imp(r, s), lambda p, q, r, s: imp(s, p))
    return ', '.join(str(i) for i, t in enumerate(tests, 1) if not any(t(*row) for row in rows))
