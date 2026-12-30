"""ข้อ 29 — 72 + 6 + 4 words come before.

``check`` sorts all words; w is the word."""
from itertools import permutations
from math import factorial

PARAMS = {'w': 'dbeac'}
ANSWER = 83
VARIANTS = [{'w': 'cbeda'}]


def solve(w='dbeac'):
    place = 1
    for k, x in enumerate(w):
        place += sum(y < x for y in w[k + 1:]) * factorial(4 - k)
    return place


def check(w='dbeac'):
    return sorted(''.join(p) for p in permutations('abcde')).index(w) + 1

