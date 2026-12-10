"""ข้อ 10 — two blue without replacement: (8/21)(7/20) = 2/15.

The answer is P(both the chosen colour). ``check`` lists every ordered pair of distinct balls."""

from fractions import Fraction
from itertools import permutations

PARAMS = {'counts': (6, 7, 8), 'colour': 2}
ANSWER = Fraction(2, 15)
VARIANTS = [{'colour': 0}, {'counts': (3, 3, 4)}, {'counts': (5, 2), 'colour': 1}]


def solve(counts=(6, 7, 8), colour=2):
    k, n = counts[colour], sum(counts)
    return Fraction(k, n) * Fraction(k - 1, n - 1)


def check(counts=(6, 7, 8), colour=2):
    balls = [c for c, k in enumerate(counts) for _ in range(k)]
    pairs = list(permutations(range(len(balls)), 2))
    return Fraction(sum(1 for i, j in pairs if balls[i] == balls[j] == colour), len(pairs))
