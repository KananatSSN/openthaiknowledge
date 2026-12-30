"""ข้อ 8 — 1 and 4 are always false, 3 fails for p true and q false, and 2 is the contrapositive: one tautology.

``check`` runs through the truth values; last = True writes ~p ∨ q in statement 3."""
from itertools import product

PARAMS = {'last': False}
ANSWER = 1
VARIANTS = [{'last': True}]


def solve(last=False):
    return 1 + last


def check(last=False):
    good = [True] * 4
    for p, q in product((True, False), repeat=2):
        imp = not p or q
        rows = ((p and not q) and (not p and q), imp == (q or not p), imp == ((not p or q) if last else (p or not q)), imp == (p and not q))
        good = [a and b for a, b in zip(good, rows)]
    return sum(good)
