"""ข้อ 2 — 1/125ˣ = 5^(−3x), so x − 1 = −3x and x = 1/4.

The answer is x with b^(x − c) = 1/(bᵏ)ˣ. ``check`` bisects on the original equation."""

from fractions import Fraction

PARAMS = {'b': 5, 'k': 3, 'c': 1}
ANSWER = Fraction(1, 4)
VARIANTS = [{'k': 2}, {'b': 2, 'k': 4, 'c': 3}, {'c': -2}]


def solve(b=5, k=3, c=1):
    return Fraction(c, 1 + k)


def check(b=5, k=3, c=1):
    g = lambda x: (x - c) + k * x                     # log_b of LHS·(bᵏ)ˣ, increasing
    lo, hi = -100.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if b ** g(mid) < 1 else (lo, mid)
    return lo
