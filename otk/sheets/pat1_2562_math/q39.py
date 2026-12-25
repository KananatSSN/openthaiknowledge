"""ข้อ 39 — multiplying by the conjugate, x/(∛(8 + x) − 2) → 3 · 2² = 12, and √(x + √(1 + x)) → 1.

The cube root is ∛(c³ + x) − c. ``check`` averages the quotient at small x on both sides."""
import math

PARAMS = {'c': 2}
ANSWER = 12
TOL = 1e-6
VARIANTS = [{'c': 1}, {'c': 3}, {'c': 5}]


def solve(c):
    return 3 * c * c


def check(c):
    g = lambda x: x * math.sqrt(x + math.sqrt(1 + x)) / ((c ** 3 + x) ** (1 / 3) - c)
    h = 1e-4
    return (g(h) + g(-h)) / 2
