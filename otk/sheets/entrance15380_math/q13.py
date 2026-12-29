"""ข้อ 13 — p is false and q true, so p ↔ q is the false one.

``check`` goes through the truth table."""
from itertools import product

PARAMS = {'ask': False}
ANSWER = '3'
VARIANTS = [{'ask': True}]


def _options(p, q):
    return (not p or q, not p and q, p == q, p or q)


def solve(ask=False):
    return ', '.join(str(i) for i, v in enumerate(_options(False, True), 1) if v == ask)


def check(ask=False):
    left = {1, 2, 3, 4}
    for p, q in product((True, False), repeat=2):
        if (not p or q) and not (p or not q):
            left &= {i for i, v in enumerate(_options(p, q), 1) if v == ask}
    return ', '.join(map(str, sorted(left)))
