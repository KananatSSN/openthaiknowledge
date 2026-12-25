"""ข้อ 33 — the variance with n − 1 is the mean of (yᵢ − yⱼ)²/2 over pairs, so the average is Σ(x − x̄)²/99 = 1100/99 = 100/9.

``size``, ``v`` and ``k`` are the 100, 11 and 15. ``check`` takes real data, and goes through all samples when there are few."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'size': 100, 'v': 11, 'k': 15}
ANSWER = Fraction(100, 9)
VARIANTS = [{'size': 6, 'v': 5, 'k': 3}, {'size': 9, 'v': 2, 'k': 4}, {'size': 10, 'v': 7, 'k': 2}]


def solve(size, v, k):
    return Fraction(v * size, size - 1)


def check(size, v, k):
    X = [Fraction(i * i % 17 + i) for i in range(size)]
    spread = lambda Y: sum(y * y for y in Y) - sum(Y) ** 2 / Fraction(len(Y))
    scale = v / (spread(X) / size)                        # the squares grow with the variance
    if comb(size, k) < 5000:
        S = [spread(Y) / (k - 1) for Y in combinations(X, k)]
    else:
        S = [(p - q) ** 2 / 2 for p, q in combinations(X, 2)]
    return scale * sum(S) / len(S)
