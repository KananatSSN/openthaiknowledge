"""ข้อ 13 — p and r are true and q false: ก is F ↔ F, true; ข is T ↔ F, false.

``check`` searches the truth table."""
from itertools import product

PARAMS = {'first': False}                       # the value of p → (q ∧ r)
ANSWER = 'ก'
VARIANTS = [{'first': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(first=False):
    if not first:
        return _label(True, False)
    # p, q, r all true, all false, or only p false: neither statement holds in every case
    return _label(False, False)


def check(first=False):
    rows = [(p, q, r) for p, q, r in product((True, False), repeat=3)
            if (not p or (q and r)) == first and (p or q) == r]
    return _label(all((p == q) == (not r) for p, q, r in rows), all(p == (q or not r) for p, q, r in rows))
