"""ข้อ 10 — 83 = 64 + 16 + 2 + 1 needs four containers, and pouring water away does not help (83 = 64 + 16 + 4 − 1). Each container measures once.

``check`` uses the signed binary form with the fewest terms; v is the 83."""
from itertools import combinations, product

PARAMS = {'v': 83}
ANSWER = 4
VARIANTS = [{'v': 95}]


def solve(v=83):
    for k in range(1, 8):
        for c in combinations((1, 2, 4, 8, 16, 32, 64), k):
            if any(sum(s * x for s, x in zip(signs, c)) == v for signs in product((1, -1), repeat=k)):
                return k


def check(v=83):
    # the form without two neighbouring non-zero digits has the fewest terms
    terms = 0
    while v:
        if v % 2:
            d = 2 - v % 4
            v -= d
            terms += 1
        v //= 2
    return terms

