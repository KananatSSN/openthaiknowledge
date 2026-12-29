"""ข้อ 32 — 3 red pairs leave 6 white pairs, so 4 white balls; 6 of the 21 pairs.

``check`` tries numbers of white balls and lists the pairs."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'red': 3, 'same': 9}
ANSWER = F(2, 7)
VARIANTS = [{'same': 13}, {'red': 4}]


def solve(red=3, same=9):
    white_pairs = same - comb(red, 2)
    w = round((1 + (1 + 8 * white_pairs) ** 0.5) / 2)
    return F(white_pairs, comb(red + w, 2))


def check(red=3, same=9):
    for w in range(2, 50):
        pairs = list(combinations('R' * red + 'W' * w, 2))
        if sum(a == b for a, b in pairs) == same:
            return F(pairs.count(('W', 'W')), len(pairs))
