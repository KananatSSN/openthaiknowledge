"""ข้อ 42 — for x < 2 the numerator is (2 − x)(x + 1), and 2 − ∛(x² + 4) = (4 − x²)/(4 + …) with bottom → 12, so the limit is
3 · 12/4 = 9.

The general form is |(x − c)(x + 1)|/(k − ∛(x² + k³ − c²)). ``check`` approaches c from the left with two steps."""
from fractions import Fraction

PARAMS = {'c': 2, 'k': 2}
ANSWER = 9
TOL = 1e-6
VARIANTS = [{'c': 1}, {'c': 3, 'k': 3}, {'c': 4, 'k': 3}]


def solve(c, k):
    return Fraction((c + 1) * 3 * k * k, 2 * c)


def check(c, k):
    g = lambda x: abs(x * x + (1 - c) * x - c) / (k - (x * x + k ** 3 - c * c) ** (1 / 3))
    h = 1e-4
    return 2 * g(c - h) - g(c - 2 * h)
