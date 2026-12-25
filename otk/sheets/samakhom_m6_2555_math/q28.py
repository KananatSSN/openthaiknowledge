"""ข้อ 28 — 33 of the C(10, 3) = 120 choices have a + b > c and a² + b² < c²: 11/40.

``n`` is the 10. ``check`` uses the largest angle."""
import math
from fractions import Fraction
from itertools import combinations

PARAMS = {'n': 10}
ANSWER = Fraction(11, 40)
VARIANTS = [{'n': 4}, {'n': 7}, {'n': 13}]


def solve(n):
    good = 0
    for c in range(1, n + 1):
        for b in range(1, c):
            # c − b < a < b with a² < c² − b²
            good += max(0, min(b - 1, math.isqrt(c * c - b * b - 1)) - (c - b))
    return Fraction(good, math.comb(n, 3))


def check(n):
    draws = list(combinations(range(1, n + 1), 3))
    cos = lambda a, b, c: Fraction(a * a + b * b - c * c, 2 * a * b)
    return Fraction(sum(-1 < cos(*d) < 0 for d in draws), len(draws))
