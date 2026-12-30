"""ข้อ 28 — 3 of 5 places.

``check`` tries all colourings; n is the 7 cells."""
from math import comb

PARAMS = {'n': 7}
ANSWER = 10
VARIANTS = [{'n': 8}]


def solve(n=7):
    return comb(n - 2, 3)


def check(n=7):
    return sum(f'{m:b}'.count('1') == 3 and '11' not in f'{m:b}' for m in range(2 ** n))

