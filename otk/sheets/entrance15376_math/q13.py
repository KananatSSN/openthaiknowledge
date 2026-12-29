"""ข้อ 13 — a false implication needs p → q true and p ↔ q false: p false and q true.

``check`` goes through the truth table."""
from itertools import product

PARAMS = {'ask': True}
ANSWER = '3'
VARIANTS = [{'ask': False}]


def _options(p, q, r):
    return (p and not q, p or not q, not (p and q) or r, not q or (p and r))


def solve(ask=True):
    rows = [_options(False, True, r) for r in (True, False)]
    return ', '.join(str(i + 1) for i in range(4) if all(bool(row[i]) == ask for row in rows))


def check(ask=True):
    left = {1, 2, 3, 4}
    for p, q, r in product((True, False), repeat=3):
        if (not p or q) and p != q:
            left -= {i for i, v in enumerate(_options(p, q, r), 1) if bool(v) != ask}
    return ', '.join(map(str, sorted(left)))
