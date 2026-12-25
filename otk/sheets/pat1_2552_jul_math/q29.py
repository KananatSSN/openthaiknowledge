"""ข้อ 29 — (aₙ − a₁)/n → d = 5, a₇ = 50 and a₁₀₀ = 50 + 93·5 = 515.

``d`` and ``total`` are the 5 and 100. ``check`` finds the first term and steps on."""
from fractions import Fraction

PARAMS = {'d': 5, 'total': 100}
ANSWER = 515
VARIANTS = [{'d': 0}, {'total': 40}, {'d': -2, 'total': 10}]


def solve(d, total):
    return Fraction(total, 2) + 93 * d


def check(d, total):
    first = next(Fraction(k, 2) for k in range(-2000, 2000) if (Fraction(k, 2) + 8 * d) + (Fraction(k, 2) + 4 * d) == total)
    for _ in range(99):
        first += d
    return first
