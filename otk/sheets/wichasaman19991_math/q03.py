"""ข้อ 3 — p false and (p ∨ q) ∧ ∼r true give q true, r false; only (∼p ∨ q) ↔ r is then false.

The answer lists the options that are false in every case that fits (``p`` and the value of the
compound are given). ``check`` rewrites ↔ as equality of 0/1 values."""
from itertools import product

PARAMS = {'p': False, 'given': True}
ANSWER = '(∼p ∨ q) ↔ r'
VARIANTS = [{'p': True}, {'p': True, 'given': False}, {'given': False}]


def solve(p=False, given=True):
    rows = [(q, r) for q, r in product((True, False), repeat=2) if ((p or q) and not r) == given]
    options = {
        '(∼p ∨ r) ↔ q': lambda q, r: (not p or r) == q,
        '(p ∨ ∼r) ↔ q': lambda q, r: (p or not r) == q,
        '(∼p ∨ q) ↔ r': lambda q, r: (not p or q) == r,
        '(p ∨ ∼q) ↔ r': lambda q, r: (p or not q) == r,
        '(∼q ∨ r) ↔ p': lambda q, r: (not q or r) == p,
    }
    return '; '.join(o for o, f in options.items() if not any(f(q, r) for q, r in rows)) or 'ไม่มี'


def check(p=False, given=True):
    P = int(p)
    alive = {'(∼p ∨ r) ↔ q': 0, '(p ∨ ∼r) ↔ q': 0, '(∼p ∨ q) ↔ r': 0, '(p ∨ ∼q) ↔ r': 0, '(∼q ∨ r) ↔ p': 0}
    for q in (0, 1):
        for r in (0, 1):
            if max(P, q) * (1 - r) != int(given):
                continue
            left_right = ((max(1 - P, r), q), (max(P, 1 - r), q), (max(1 - P, q), r),
                          (max(P, 1 - q), r), (max(1 - q, r), P))
            for o, (a, b) in zip(alive, left_right):
                alive[o] += 1 - abs(a - b)
    return '; '.join(o for o, n in alive.items() if n == 0) or 'ไม่มี'
