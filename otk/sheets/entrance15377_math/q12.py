"""ข้อ 12 — the false statement forces p, q true and r, s false; then r → s is true, and q true makes B true.

``check`` goes through the truth table."""
from itertools import product

PARAMS = {'deny_r': False}
ANSWER = 'A จริง, B จริง'
VARIANTS = [{'deny_r': True}]


def _say(a, b):
    return ', '.join(f"{n} {'จริง' if v else 'เท็จ'}" for n, v in (('A', a), ('B', b)))


def solve(deny_r=False):
    # deny_r: the last bracket is ~r ∨ s instead of r ∨ s, so r is true and A fails
    return _say(not deny_r, True)


def check(deny_r=False):
    seen = set()
    for p, q, r, s in product((True, False), repeat=4):
        last = (not r if deny_r else r) or s
        if not (not p or not q or last):
            seen.add((not (p and q) or not r or s, not (not (p or r) or s) or q))
    assert len(seen) == 1
    return _say(*seen.pop())
