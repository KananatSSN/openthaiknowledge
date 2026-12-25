"""ข้อ 20 — (x₁ + x₂ − 2x̄)/s = (x₃ − x̄)/s gives x̄ = x₁ + x₂ − x₃.

``c`` are the factors of z₁, z₂ and z₃ in the condition with 0 on the right. The answer is the factors of x₁, x₂ and x₃ in the mean. ``check``
solves the condition for the mean with one x equal to 1 and the others 0."""
from fractions import Fraction

PARAMS = {'c': (1, 1, -1)}
ANSWER = (1, 1, -1)
VARIANTS = [{'c': (1, 1, 1)}, {'c': (1, -2, -1)}, {'c': (3, 1, -2)}]


def solve(c):
    return tuple(Fraction(v, sum(c)) for v in c)


def check(c):
    def mean(x):
        s = 7                                             # any deviation gives the same mean
        left = lambda m: sum(Fraction(k * (v - m), s) for k, v in zip(c, x))
        return -left(0) / (left(1) - left(0))
    return tuple(mean([i == j for j in range(3)]) for i in range(3))
