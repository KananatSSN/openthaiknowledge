"""ข้อ 13 — the denial of s → r is s ∧ ~r, with s = ~p ∨ q.

``check`` compares truth tables."""
from itertools import product

PARAMS = {'negate': True}
ANSWER = '3'
VARIANTS = [{'negate': False}]


def solve(negate=True):
    # rows pqr where each option is true, against those where the statement is false (or true)
    false = {'TTF', 'FTF', 'FFF'}
    rows = {a + b + c for a in 'TF' for b in 'TF' for c in 'TF'}
    goal = false if negate else rows - false
    options = ({'TFF'}, rows - {'FTT'}, {'TTF', 'FTF', 'FFF'}, {'TFT', 'TTF', 'TFF', 'FTF', 'FFF'})
    return ', '.join(str(i) for i, o in enumerate(options, 1) if o == goal) or 'ไม่มี'


def check(negate=True):
    rows = list(product((True, False), repeat=3))
    goal = [(not (not p or q) or r) != negate for p, q, r in rows]
    options = (lambda p, q, r: (p and not q) and not r, lambda p, q, r: (p or not q) or not r,
               lambda p, q, r: (not p or q) and not r, lambda p, q, r: (p and not q) or not r)
    return ', '.join(str(i) for i, o in enumerate(options, 1) if [bool(o(*w)) for w in rows] == goal) or 'ไม่มี'
