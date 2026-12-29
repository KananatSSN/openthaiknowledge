"""ข้อ 5 — the premises of 4 make p false, so 4 is false when p is false and they hold.

``check`` goes through the truth table."""
from itertools import product

PARAMS = {'end': True}                          # 4 ends in ↔ p; False: → ~p
ANSWER = '4'
VARIANTS = [{'end': False}]


def solve(end=True):
    return '4' if end else 'ไม่มี'


def check(end=True):
    bad = set()
    for p, q, r, s in product((True, False), repeat=4):
        left = (not p or q) and (not q or r) and (s or not r) and not s
        values = ((p or (q and r)) == ((p or q) and (p or r)), True, (not (p or q) or r) == (r or (not p and not q)),
                  left == p if end else not left or not p)
        bad |= {i for i, v in enumerate(values, 1) if not v}
    return ', '.join(map(str, sorted(bad))) or 'ไม่มี'
