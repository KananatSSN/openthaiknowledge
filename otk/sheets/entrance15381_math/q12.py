"""ข้อ 12 — p, q and then r are all true, which leaves only the first option true.

``check`` goes through the truth table."""
from itertools import product

PARAMS = {'ask': True}
ANSWER = '1'
VARIANTS = [{'ask': False}]


def _options(p, q, r):
    return (q and (r or p), not r or not p or not q, not p and (q or r), (not p and q) or not r)


def solve(ask=True):
    return ', '.join(str(i) for i, v in enumerate(_options(True, True, True), 1) if bool(v) == ask)


def check(ask=True):
    left = {1, 2, 3, 4}
    for p, q, r in product((True, False), repeat=3):
        if p and (not p or q) and (not p or not q or r):
            left &= {i for i, v in enumerate(_options(p, q, r), 1) if bool(v) == ask}
    return ', '.join(map(str, sorted(left)))
