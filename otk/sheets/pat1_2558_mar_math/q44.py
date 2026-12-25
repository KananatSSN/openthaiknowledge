"""ข้อ 44 — 1 − 1/k² = (k − 1)(k + 1)/k², so aₙ = (n + 1)/(2n) → ½.

The product starts at k = ``start``. ``check`` multiplies the factors and removes the 1/n error by comparing two products."""
from fractions import Fraction

PARAMS = {'start': 2}
ANSWER = 0.5
TOL = 1e-6
VARIANTS = [{'start': 3}, {'start': 4}, {'start': 10}]


def solve(start):
    return Fraction(start - 1, start)


def check(start):
    def part(n):
        value = 1.0
        for k in range(start, n + 1):
            value *= 1 - 1 / (k * k)
        return value
    return 2 * part(8000) - part(4000)
