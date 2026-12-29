"""ข้อ 13 — ~p → ~r is false only for p false, r true; q is free, so only an option resting on r alone is sure.

``check`` goes through the truth table."""
from itertools import product

PARAMS = {'ask': True}
ANSWER = '4'
VARIANTS = [{'ask': False}]


def _options(p, q, r):
    return (q or (p and r), (p or q) and r, q and (p or r), (p and q) or r)


def solve(ask=True):
    rows = [_options(False, q, True) for q in (True, False)]
    return ', '.join(str(i + 1) for i in range(4) if all(bool(row[i]) == ask for row in rows)) or 'ไม่มี'


def check(ask=True):
    left = {1, 2, 3, 4}
    for p, q, r in product((True, False), repeat=3):
        if (not p or q) and not (p or not r):
            left &= {i for i, v in enumerate(_options(p, q, r), 1) if bool(v) == ask}
    return ', '.join(map(str, sorted(left))) or 'ไม่มี'
