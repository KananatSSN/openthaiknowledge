"""ข้อ 14 — p and q are true, and r → s, s ↔ t leave r, s, t open; (p ∧ t) → s follows from s ↔ t.

``check`` runs through all truth values; know = True adds the premise r."""
from itertools import product

PARAMS = {'know': False}
ANSWER = 'ค'
VARIANTS = [{'know': True}]


def solve(know=False):
    return 'ก, ข, ค, ง, จ' if know else 'ค'


def check(know=False):
    good = [True] * 5
    for p, q, r, s, t in product((True, False), repeat=5):
        if p and q and (not r or s) and s == t and (r or not know):
            rows = (not p or s, not q or t, not (p and t) or s, r == t, q == s)
            good = [a and b for a, b in zip(good, rows)]
    return ', '.join(k for k, ok in zip('กขคงจ', good) if ok)
