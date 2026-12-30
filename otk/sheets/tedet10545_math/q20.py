"""ข้อ 20 — 2⁹ less the two codes with one digit.

``check`` chooses the places of the 3s; n is the number of digits."""
from itertools import product
from math import comb

PARAMS = {'n': 9}
ANSWER = 510
VARIANTS = [{'n': 8}]


def solve(n=9):
    return sum(len(set(c)) == 2 for c in product('37', repeat=n))


def check(n=9):
    return sum(comb(n, k) for k in range(1, n))

