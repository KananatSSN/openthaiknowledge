"""ข้อ 28 — of the 12 pairs only (2, 4) and (3, 6) have b = 2a, so the probability is 2/12 = 1/6.

The answer is P(b = ka). ``solve`` counts the a whose ka lies in B; ``check`` lists every pair."""

from fractions import Fraction

PARAMS = {'A': (1, 2, 3), 'B': (4, 5, 6, 7), 'k': 2}
ANSWER = Fraction(1, 6)
VARIANTS = [{'k': 3}, {'A': (1, 2, 3, 4), 'B': (2, 4, 6, 8)}, {'A': (2, 5), 'B': (4, 10, 15), 'k': 1}]


def solve(A=(1, 2, 3), B=(4, 5, 6, 7), k=2):
    return Fraction(sum(1 for a in A if k * a in B), len(A) * len(B))


def check(A=(1, 2, 3), B=(4, 5, 6, 7), k=2):
    pairs = [(a, b) for a in A for b in B]
    return Fraction(sum(1 for a, b in pairs if b == k * a), len(pairs))
