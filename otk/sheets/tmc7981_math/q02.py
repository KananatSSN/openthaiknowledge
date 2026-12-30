"""ข้อ 2 — 1 is equivalent to t, 2 is always false, and in 3 one of m → c and c → t is always true: only 3.

``check`` runs through all truth values; both = True replaces the "or" at the end of 3 by "and"."""
from itertools import product

PARAMS = {'both': False}
ANSWER = '3'
VARIANTS = [{'both': True}]


def solve(both=False):
    return 'ไม่มี' if both else '3'


def check(both=False):
    good = [True] * 3
    for t, m, c in product((True, False), repeat=3):
        p, q = not m or c, not c or t
        rows = (not (not m or (not t or m)) or t, (t == m) == (not (not t or m) or (not t and m)),
                not (not t or m or c) or (p and q if both else p or q))
        good = [a and b for a, b in zip(good, rows)]
    return ', '.join(k for k, ok in zip('123', good) if ok) or 'ไม่มี'
