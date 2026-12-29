"""ข้อ 34 — p → q is true, so r is true, and both statements follow.

``check`` goes through the truth table."""
from itertools import product

PARAMS = {'given': True}                        # (p → q) → r is given
ANSWER = '(1), (2)'
VARIANTS = [{'given': False}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(given=True):
    # without it p → q still gives (1), but q true with p, r false breaks (2)
    return _label(True, given)


def check(given=True):
    rows = [(p, q, r) for p, q, r in product((True, False), repeat=3) if (not p or q) and (not given or not (not p or q) or r)]
    return _label(all(not p or r or q for p, q, r in rows), all(not (q and not r) or p for p, q, r in rows))
