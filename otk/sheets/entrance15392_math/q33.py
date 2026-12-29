"""ข้อ 33 — 3 red and 2 white: 20·6; 4 red and 1 white: 15·4; five red is not a mix.

``check`` lists the choices."""
from itertools import combinations
from math import comb

PARAMS = {'white': 4}
ANSWER = 180
VARIANTS = [{'white': 5}]


def solve(white=4):
    return comb(6, 3) * comb(white, 2) + comb(6, 4) * white


def check(white=4):
    n = 0
    for c in combinations(range(6 + white), 5):
        red = sum(i < 6 for i in c)
        n += 5 - red < red < 5
    return n
