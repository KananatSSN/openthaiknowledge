"""ข้อ 31 — only white with white matches: 1 − (3 · 1)/(5 · 4).

``check`` lists the outfits."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'shirts': 'WWWBB', 'trousers': 'WGGG'}
ANSWER = 0.85
VARIANTS = [{'trousers': 'WWGG'}, {'shirts': 'WWBBB'}]


def solve(shirts='WWWBB', trousers='WGGG'):
    return 1 - F(shirts.count('W') * trousers.count('W'), len(shirts) * len(trousers))


def check(shirts='WWWBB', trousers='WGGG'):
    pairs = list(product(shirts, trousers))
    return F(sum(a != b for a, b in pairs), len(pairs))
