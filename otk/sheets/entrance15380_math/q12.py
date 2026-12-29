"""ข้อ 12 — p and q are true and r false: s → (t → q) is true and r ∧ p false, so A is false.

``check`` collects the values of A over all s and t."""
from itertools import product

PARAMS = {'last': 'r and p'}
ANSWER = '2'
VARIANTS = [{'last': 'r or p'}]


def solve(last='r and p'):
    return '2' if last == 'r and p' else '1'


def check(last='r and p'):
    seen = set()
    for p, q, r, s, t in product((True, False), repeat=5):
        if p and q and not r:
            right = (r and p) if last == 'r and p' else (r or p)
            seen.add((not s or not t or q) == right)
    return {(True,): '1', (False,): '2'}[tuple(seen)]
