"""ข้อ 31 — each root is √2(1 + 4/(4n² − 1)), so the sum is √2(98 + 2 − 2/197) ≈ 141.4: 141.

``n`` is the 98. ``check`` adds the roots."""
import math
from fractions import Fraction

PARAMS = {'n': 98}
ANSWER = 141
VARIANTS = [{'n': 10}, {'n': 1}, {'n': 500}]


def solve(n):
    s = n + 2 - Fraction(2, 2 * n + 1)
    return math.isqrt(math.floor(2 * s * s))


def check(n):
    a = lambda k: 1 + 8 / k ** 2
    return math.floor(sum(math.sqrt(a(2 * j - 1) + a(2 * j + 1)) for j in range(1, n + 1)))
