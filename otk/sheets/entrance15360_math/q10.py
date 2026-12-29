"""ข้อ 10 — choose the places of the four zeros and fill the other two with 1–9: 15 · 81.

``check`` counts over all the numbers written with leading zeros."""
from math import comb

PARAMS = {'n': 6, 'zeros': 4}
ANSWER = 1215
VARIANTS = [{'zeros': 3}, {'n': 5, 'zeros': 2}]


def solve(n=6, zeros=4):
    return comb(n, zeros) * 9 ** (n - zeros)


def check(n=6, zeros=4):
    return sum(str(k).zfill(n).count('0') == zeros for k in range(10 ** n))
