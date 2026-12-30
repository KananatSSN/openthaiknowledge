"""ข้อ 15 — 3^(pqrstu) = 9, so the product is 2.

``check`` multiplies logarithms; last is the 9."""
from math import log

PARAMS = {'last': 9}
ANSWER = 2
VARIANTS = [{'last': 27}]


def solve(last=9):
    k = 0
    while last > 1:
        last //= 3
        k += 1
    return k


def check(last=9):
    v = 1.0
    for a, b in ((3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, last)):
        v *= log(b) / log(a)
    return round(v, 9)
