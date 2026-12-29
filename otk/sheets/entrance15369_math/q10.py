"""ข้อ 10 — ~t gives q, q gives p and p gives r ∨ s, which is ~r → s.

``check`` searches the truth table."""
from itertools import product

PARAMS = {'join': 'or'}                         # the second premise: p → (r ∨ s) or p → (r ∧ s)
ANSWER = '4'
VARIANTS = [{'join': 'and'}]


def solve(join='or'):
    # the pairs (r, s) left over
    left = {'TT', 'TF', 'FT'} if join == 'or' else {'TT'}
    false = ('FT', 'TT', 'TT', 'FF')            # the pair that makes each option false
    return ', '.join(str(i) for i, f in enumerate(false, 1) if f not in left)


def check(join='or'):
    good = {1, 2, 3, 4}
    for p, q, r, s, t in product((True, False), repeat=5):
        second = (r or s) if join == 'or' else (r and s)
        if (p or not q) and (not p or second) and (q or t) and not t:
            values = (not s or r, not s or not r, not r or not s, r or s)
            good &= {i for i, v in enumerate(values, 1) if v}
    return ', '.join(map(str, sorted(good)))
