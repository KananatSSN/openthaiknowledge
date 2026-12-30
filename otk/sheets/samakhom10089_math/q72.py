"""ข้อ 72 — 6!/6⁶ = 720/46,656 = 5/324.

``check`` lists all throws; n is the number of dice."""
from itertools import product
from math import perm

PARAMS = {'n': 6}
ANSWER = 5 / 324
VARIANTS = [{'n': 4}]


def solve(n=6):
    return perm(6, n) / 6 ** n


def check(n=6):
    return sum(len(set(t)) == n for t in product(range(6), repeat=n)) / 6 ** n
