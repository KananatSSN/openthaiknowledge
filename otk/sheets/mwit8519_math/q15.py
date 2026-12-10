"""ข้อ 15 — one secret box among 12, a customer buys 2: P(secret) = 2/12 = 1/6.

The answer is the probability. ``check`` lists every pair of boxes.
"""

from fractions import Fraction
from itertools import combinations

PARAMS = {"N": 12, "k": 2}
ANSWER = 1 / 6
VARIANTS = [{"k": 1}, {"N": 20, "k": 5}, {"N": 6, "k": 3}]
TOL = 1e-12


def solve(N=12, k=2):
    return float(Fraction(k, N))


def check(N=12, k=2):
    pairs = list(combinations(range(N), k))
    return sum(1 for p in pairs if 0 in p) / len(pairs)
