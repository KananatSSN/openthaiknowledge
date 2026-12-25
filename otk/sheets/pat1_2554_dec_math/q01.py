"""ข้อ 1 — ∼p → q is false only when p and q are both false. ก: (p ↔ r) → [(p ∨ r) → q] is then true for either r, not false. ข: T → (T → F) is
false, not true. Both are wrong.

``claims`` are the truth values the paper gives to ก and ข; ``given`` is the value of ∼p → q. ``check`` works with 0 and 1."""
from itertools import product

PARAMS = {'claims': (False, True)}
ANSWER = 'ไม่มี'
VARIANTS = [{'claims': (True, False)}, {'claims': (True, True)}, {'claims': (False, False)}]


def solve(claims):
    imp = lambda u, v: (not u) or v
    p = q = False
    good = [True, True]
    for r in (True, False):
        values = (imp(p == r, imp(p or r, q)), imp(imp(p, r), imp(not q, p)))
        good = [g and v == c for g, v, c in zip(good, values, claims)]
    return ''.join(n for n, g in zip('กข', good) if g) or 'ไม่มี'


def check(claims):
    miss = [0, 0]
    for p, q, r in product((0, 1), repeat=3):
        if 1 - (1 - p) * (1 - q):                        # ∼p → q is true
            continue
        same = p * r + (1 - p) * (1 - r)
        either = p + r - p * r
        first = 1 - same * (either * (1 - q))
        second = 1 - (1 - p * (1 - r)) * ((1 - q) * (1 - p))
        for i, v in enumerate((first, second)):
            miss[i] += v != claims[i]
    return ''.join(n for n, m in zip('กข', miss) if m == 0) or 'ไม่มี'
