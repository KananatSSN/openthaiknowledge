"""ข้อ 26 — a₁ + b₁ = 100 and a₁₀₀ + b₁₀₀ = 100, so the sum is 100 · 100 = 10,000.

``check`` adds the terms for a chosen difference."""
from fractions import Fraction

PARAMS = {'last': 100}
ANSWER = 10000
VARIANTS = [{'last': 298}]


def solve(last=100):
    return 100 * (25 + 75 + last) // 2


def check(last=100):
    d = Fraction(3, 7)
    e = Fraction(last - 100, 99) - d
    return sum(25 + k * d + 75 + k * e for k in range(100))
