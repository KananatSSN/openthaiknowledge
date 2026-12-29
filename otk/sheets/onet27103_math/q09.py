"""ข้อ 9 — 2 = p + p + 3 gives p = −1/2 and d = 3/2: S₁₀ = 5(−1 + 13.5) = 62.5.

``check`` adds the terms."""
from fractions import Fraction

PARAMS = {'middle': 1, 'add': 3, 'n': 10}
ANSWER = 62.5
VARIANTS = [{'add': 7}, {'n': 20}, {'middle': 4, 'add': 2, 'n': 8}]


def solve(middle=1, add=3, n=10):
    p, d = middle - Fraction(add, 2), Fraction(add, 2)
    return Fraction(n, 2) * (2 * p + (n - 1) * d)


def check(middle=1, add=3, n=10):
    p, = [Fraction(k, 2) for k in range(-60, 61) if k + add == 2 * middle]
    term, step, total = p, middle - p, Fraction(0)
    for _ in range(n):
        total, term = total + term, term + step
    return total
