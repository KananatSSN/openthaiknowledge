"""ข้อ 13 — r → s → ~p → q, so r → q follows; r → p and r → t can fail.

``check`` runs through all truth values; third = False drops the premise ~r ∨ s."""
from itertools import product

PARAMS = {'third': True}
ANSWER = 'ข'
VARIANTS = [{'third': False}]


def solve(third=True):
    # without ~r ∨ s nothing is known about r
    return 'ข' if third else 'ไม่มี'


def check(third=True):
    good = [True] * 3
    for p, q, r, s, t in product((True, False), repeat=5):
        if (p or q) and (not p or not s) and (not q or not t) and (not third or not r or s):
            good = [a and (not r or b) for a, b in zip(good, (p, q, t))]
    return ', '.join(k for k, ok in zip('กขค', good) if ok) or 'ไม่มี'
