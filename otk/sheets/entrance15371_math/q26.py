"""ข้อ 26 — each marble is as likely to be second as any other: 3/10.

``check`` lists the ordered pairs."""
from fractions import Fraction as F
from itertools import permutations

PARAMS = {'red': 3, 'white': 5, 'black': 2}
ANSWER = 0.3
VARIANTS = [{'red': 4}, {'black': 7}]


def solve(red=3, white=5, black=2):
    return F(red, red + white + black)


def check(red=3, white=5, black=2):
    pairs = list(permutations('r' * red + 'w' * white + 'b' * black, 2))
    return F(sum(b == 'r' for _, b in pairs), len(pairs))
