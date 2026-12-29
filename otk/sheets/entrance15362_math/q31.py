"""ข้อ 31 — 12/(n(n − 1)) = 2/15 gives n = 10, so 3 red and 3 green; one green and three of the other 7, not all white.

``check`` lists every draw of four."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'white': 4, 'chance': F(2, 15)}
ANSWER = F(31, 70)
VARIANTS = [{'chance': F(3, 14)}, {'white': 5, 'chance': F(5, 18)}]


def _count(white, chance):
    return next(k for k in range(1, 50) if chance == F(comb(white, 2), comb(white + 2 * k, 2)))


def solve(white=4, chance=F(2, 15)):
    k = _count(white, chance)
    return F(k * (comb(white + k, 3) - comb(white, 3)), comb(white + 2 * k, 4))


def check(white=4, chance=F(2, 15)):
    for k in range(1, 50):
        balls = 'W' * white + 'R' * k + 'G' * k
        pairs = list(combinations(balls, 2))
        if F(pairs.count(('W', 'W')), len(pairs)) == chance:
            draws = list(combinations(balls, 4))
            return F(sum(d.count('G') == 1 and 'R' in d for d in draws), len(draws))
