"""ข้อ 10 — ก q is true, so q ∨ r is, so s; p gives ~r. ข if P(x) then not Q(x), so R(x). Both are valid.

``check`` looks for a row with true premises and a false conclusion."""
from itertools import product

PARAMS = {'drop': None}
ANSWER = 'ก, ข'
VARIANTS = [{'drop': 'p → ~r'}, {'drop': 'Q ∨ R'}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(drop=None):
    # without p → ~r nothing speaks against r; without Q ∨ R nothing gives R
    return _label(drop != 'p → ~r', drop != 'Q ∨ R')


def check(drop=None):
    first = second = True
    for p, q, r, s in product((True, False), repeat=4):
        if p and q and (not (q or r) or (s and p)) and (drop == 'p → ~r' or not p or not r):
            first &= s and not r
        P, Q, R = p, q, r
        if (not P or not Q) and (drop == 'Q ∨ R' or Q or R):
            second &= not P or R
    return _label(first, second)
