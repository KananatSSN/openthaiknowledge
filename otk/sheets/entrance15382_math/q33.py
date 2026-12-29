"""ข้อ 33 — (4 · 3 + 2 · 1)/(10 · 9).

``check`` lists the ordered pairs."""
from fractions import Fraction as F
from itertools import permutations

PARAMS = {'red': 4, 'blue': 2}
ANSWER = F(7, 45)
VARIANTS = [{'red': 3}, {'blue': 3}]


def solve(red=4, blue=2):
    return F(red * (red - 1) + blue * (blue - 1), 90)


def check(red=4, blue=2):
    bulbs = [('R', i < red) for i in range(6)] + [('B', i < blue) for i in range(4)]
    pairs = list(permutations(bulbs, 2))
    return F(sum(p[0] == q[0] and p[1] and q[1] for p, q in pairs), len(pairs))
