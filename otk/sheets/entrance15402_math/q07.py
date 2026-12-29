"""ข้อ 7 — |z²| = √(4 + 12) = 4, so |z|² = 4 for each root.

``check`` takes the square root of the complex number."""
from math import sqrt

PARAMS = {'a': -2, 'b': -2 * sqrt(3)}
ANSWER = 8
VARIANTS = [{'a': 3, 'b': 4}]


def solve(a=-2, b=-2 * sqrt(3)):
    return 2 * sqrt(a * a + b * b)


def check(a=-2, b=-2 * sqrt(3)):
    z = complex(a, b) ** 0.5
    return abs(z) ** 2 + abs(-z) ** 2
