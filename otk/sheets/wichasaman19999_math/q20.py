"""ข้อ 20 — a²₂ₖ₋₁ − a²₂ₖ = (a₂ₖ₋₁ − a₂ₖ)(a₂ₖ₋₁ + a₂ₖ) = −d(a₂ₖ₋₁ + a₂ₖ), so the sum is −d · S₅₀ = −2 · 25(5 + 103) = −5,400.

The answer is the alternating sum of squares. ``check`` squares and adds the terms."""

from fractions import Fraction

PARAMS = {'first': 5, 'last': 103, 'n': 50}
ANSWER = -5400
VARIANTS = [{'last': 54}, {'first': -3, 'last': 25, 'n': 8}, {'first': 1, 'last': 100, 'n': 100}]


def solve(first=5, last=103, n=50):
    d = Fraction(last - first, n - 1)
    return -d * Fraction(n * (first + last), 2)


def check(first=5, last=103, n=50):
    d = Fraction(last - first, n - 1)
    return sum((-1) ** i * (first + i * d) ** 2 for i in range(n))
