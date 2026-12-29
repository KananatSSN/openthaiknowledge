"""ข้อ 32 — (6/10)(4/9).

``check`` lists the ways to fill the three posts."""
from fractions import Fraction as F
from itertools import permutations

PARAMS = {'men': 6, 'women': 4}
ANSWER = F(4, 15)
VARIANTS = [{'men': 5}, {'women': 3}]


def solve(men=6, women=4):
    n = men + women
    return F(men * women, n * (n - 1))


def check(men=6, women=4):
    ways = list(permutations('m' * men + 'w' * women, 3))
    return F(sum(w[0] == 'm' and w[2] == 'w' for w in ways), len(ways))
