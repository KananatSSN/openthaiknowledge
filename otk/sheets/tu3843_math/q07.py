"""ข้อ 7 — k/k^(n+1) = 1/kⁿ, so the quotient is (alternating Σ1/kⁿ)/(Σ1/kⁿ) = 1 − 2^(1−n) = 15/16: n = 5 and n² + 1 = 26.

The answer is n² + 1. ``check`` sums both series numerically and tries n."""

from fractions import Fraction

PARAMS = {'ratio': (15, 16)}
ANSWER = 26
VARIANTS = [{'ratio': (7, 8)}, {'ratio': (31, 32)}, {'ratio': (3, 4)}]


def solve(ratio=(15, 16)):
    r = Fraction(*ratio)
    n = 1
    while 1 - Fraction(2) ** (1 - n) != r:
        n += 1
        assert n < 60
    return n * n + 1


def check(ratio=(15, 16)):
    for n in range(2, 12):
        num = sum((-1) ** (k + 1) * k / k ** (n + 1) for k in range(1, 20000))
        den = sum(k / k ** (n + 1) for k in range(1, 20000))
        if abs(num / den - ratio[0] / ratio[1]) < 1e-6:
            return n * n + 1
    return None
