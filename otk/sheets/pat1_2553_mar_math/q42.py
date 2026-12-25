"""ข้อ 42 — 72n + 60 = 70(n + 1) gives n = 5. Σx² = 5(600 + 72²) + 60² = 32520, and 32520/6 − 70² = 520.

``check`` builds a group with that mean and variance."""
from fractions import Fraction

PARAMS = {'mean': 72, 'var': 600, 'new': 60, 'after': 70}
ANSWER = 520
VARIANTS = [{'after': 69}, {'new': 48}, {'mean': 50, 'var': 16, 'after': 51}]


def solve(mean, var, new, after):
    n = Fraction(after - new, mean - after)
    return (n * (var + mean * mean) + new * new) / (n + 1) - after * after


def check(mean, var, new, after):
    n = next(n for n in range(1, 1000) if mean * n + new == after * (n + 1))
    # adding a point at distance d: n·var/(n + 1) + n·d²/(n + 1)²
    d = new - mean
    return Fraction(n * var, n + 1) + Fraction(n * d * d, (n + 1) ** 2)
