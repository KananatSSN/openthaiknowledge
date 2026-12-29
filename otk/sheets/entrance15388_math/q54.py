"""ข้อ 54 — 1 − (5 · 4 · 3)/5³.

``check`` lists the choices."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'songs': 5}
ANSWER = F(13, 25)
VARIANTS = [{'songs': 4}, {'songs': 6}]


def solve(songs=5):
    return 1 - F((songs - 1) * (songs - 2), songs ** 2)


def check(songs=5):
    c = list(product(range(songs), repeat=3))
    return F(sum(len(set(x)) < 3 for x in c), len(c))
