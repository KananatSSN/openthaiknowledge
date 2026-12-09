"""ข้อ 11 — ordered pairs of different cards with product 400: 400 has 15 divisors, less the pair 20 × 20: 14 of 400 × 399, i.e.
1/11400.

The answer is the probability. ``check`` tries every ordered pair."""

from fractions import Fraction

PARAMS = {'n': 400, 'target': 400}
ANSWER = 1 / 11400
VARIANTS = [{'target': 100}, {'n': 100, 'target': 100}, {'n': 50, 'target': 36}]
TOL = 1e-15


def solve(n=400, target=400):
    k = sum(1 for d in range(1, n + 1) if target % d == 0 and target // d <= n and d * d != target)
    return float(Fraction(k, n * (n - 1)))


def check(n=400, target=400):
    k = sum(1 for a in range(1, n + 1) for b in range(1, n + 1) if a != b and a * b == target)
    return k / (n * (n - 1))
