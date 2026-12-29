"""ข้อ 47 — Multiplying by 9! gives the binomial coefficients with odd k, 2⁸ in all: m + n = 8 + 9 = 17.

``check`` adds the fractions and searches for m and n."""
from fractions import Fraction
from math import factorial

PARAMS = {'n': 9}
ANSWER = 17
VARIANTS = [{'n': 5}]


def solve(n=9):
    return (n - 1) + n


def check(n=9):
    total = sum(Fraction(1, factorial(k) * factorial(n - k)) for k in range(1, n + 1, 2))
    hits = [m + j for j in range(1, 30) for m in range(1, 60) if total * factorial(j) == 2 ** m]
    assert len(hits) == 1
    return hits[0]
