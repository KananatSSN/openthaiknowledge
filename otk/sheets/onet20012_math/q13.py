"""ข้อ 13 — Five different parts take five different colours out of 10: 10 · 9 · 8 · 7 · 6 = 10!/5!.

``check`` counts the colourings."""
from itertools import permutations
from math import factorial

PARAMS = {'colours': 10, 'parts': 5}
ANSWER = 30240
VARIANTS = [{'colours': 8}, {'parts': 3}, {'colours': 6, 'parts': 4}]


def solve(colours=10, parts=5):
    return factorial(colours) // factorial(colours - parts)


def check(colours=10, parts=5):
    return sum(1 for _ in permutations(range(colours), parts))
