"""ข้อ 2.15 — four 7s, the ends 3 and 15, and four other different values: the least mean uses 4, 5, 6, 8 (6.9), the greatest 11–14
(9.6): 10|a − b| = 27.

The answer is 10|a − b|. ``check`` tries every choice of the four other values."""

from fractions import Fraction

PARAMS = {'lo': 3, 'hi': 15, 'rep': 7, 'k': 4}
ANSWER = 27
VARIANTS = [{'hi': 18}, {'lo': 1}, {'rep': 9}]
NOTE = 'The middle of the stem is clipped; read as: the other six values differ from each other and from 7.'


def solve(lo=3, hi=15, rep=7, k=4):
    pool = [v for v in range(lo + 1, hi) if v != rep]
    small, big = sum(pool[:k]), sum(pool[-k:])
    return big - small


def check(lo=3, hi=15, rep=7, k=4):
    from itertools import combinations
    means = [Fraction(lo + hi + 4 * rep + sum(c), 10) for c in combinations(range(lo + 1, hi), k) if rep not in c]
    return int(10 * (max(means) - min(means)))
