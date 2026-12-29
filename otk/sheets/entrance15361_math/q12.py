"""ข้อ 12 — the disjunction is false only when p differs from r and from q, so q = r = ~p; test the four options there.

``check`` goes through the whole truth table."""
from itertools import product

PARAMS = {'ask': False}
ANSWER = '4'
VARIANTS = [{'ask': True}]


def _options(p, q, r):
    return (p or q or r, p or (q and r), p or q or not r, p and q and not r)


def solve(ask=False):
    rows = [_options(p, not p, not p) for p in (True, False)]
    return ', '.join(str(i + 1) for i in range(4) if all(bool(row[i]) == ask for row in rows))


def check(ask=False):
    left = {1, 2, 3, 4}
    for p, q, r in product((True, False), repeat=3):
        if not (((not p) == (not r)) or p == q):
            left -= {i for i, v in enumerate(_options(p, q, r), 1) if bool(v) != ask}
    return ', '.join(map(str, sorted(left)))
