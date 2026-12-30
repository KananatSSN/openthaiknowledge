"""ข้อ 2 — 1 + 4 + 9 + 16, between 0.54 and 19.2.

``check`` looks at every integer between them; b is the 15."""
from fractions import Fraction
from math import isqrt

PARAMS = {'b': 15}
ANSWER = 30
VARIANTS = [{'b': 30}]


def solve(b=15):
    low = Fraction(9, 20) * Fraction(1, 5) + Fraction(9, 20)
    high = Fraction(6, 5) * b + Fraction(6, 5)
    return sum(k * k for k in range(1, 100) if low < k * k < high)


def check(b=15):
    low, high = Fraction(54, 100), Fraction(12 * (b + 1), 10)
    return sum(n for n in range(int(high) + 1) if low < n < high and isqrt(n) ** 2 == n)

