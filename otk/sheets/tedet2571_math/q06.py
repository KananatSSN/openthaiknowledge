"""ข้อ 6 — 11(A + B) is a square only for A + B = 11: four pairs with the sum 121.

``check`` tests every two-digit number; b is the base 10 of the numerals."""
from math import isqrt

PARAMS = {'b': 10}
ANSWER = 484
VARIANTS = [{'b': 16}]


def solve(b=10):
    n = next(k for k in range(1, 2 * b) if isqrt((b + 1) * k) ** 2 == (b + 1) * k)
    count = sum(1 <= n - x <= b - 1 for x in range(1, b))
    return (b + 1) * n * count // 2


def check(b=10):
    squares = {k * k for k in range(1, 200)}
    return sum(x * b + y for x in range(1, b) for y in range(1, b) if (x * b + y) + (y * b + x) in squares)

