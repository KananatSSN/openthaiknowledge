"""ข้อ 2 — If r ∧ ~s holds, the implication is true unless p and q are both false: 3 cases; the other way s must be true and the second fails.

``check`` goes through the 16 rows; ``want`` is the truth value of the first statement."""
from itertools import product

PARAMS = {'want': True}
ANSWER = 3
VARIANTS = [{'want': False}]


def solve(want=True):
    # the implication fails only for p = q = F, r = T
    count = 0
    for r, s in product((True, False), repeat=2):
        for p, q in product((True, False), repeat=2):
            left = not (r and not p and not q)
            if (left == (r and not s)) == want and (not s or (p and q and not r)):
                count += 1
    return count


def check(want=True):
    def implies(a, b):
        return b if a else True
    rows = [(implies(not p or q, q or not r) is (r and not s), implies(p, not q or r) and s)
            for p, q, r, s in product((True, False), repeat=4)]
    return sum(a is want and not b for a, b in rows)
