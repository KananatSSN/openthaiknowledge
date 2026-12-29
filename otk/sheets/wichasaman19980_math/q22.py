"""ข้อ 22 — f′(x) = −3(x − 1)(x + 1), so f(x) = −x³ + 3x + 3 and f(1) = 5.

The maximum is at x = p and the minimum at x = q (p > q); the answer is f(p).
``check`` integrates f′ from 0 with Simpson's rule, which is exact here."""
from fractions import Fraction

PARAMS = {'p': 1, 'q': -1, 'c': 3}
ANSWER = 5
VARIANTS = [{'p': 2}, {'q': -3}, {'p': 4, 'q': 1, 'c': -2}]


def solve(p=1, q=-1, c=3):
    a, b = Fraction(3 * (p + q), 2), -3 * p * q
    return -p ** 3 + a * p * p + b * p + c


def check(p=1, q=-1, c=3):
    def slope(x):
        return -3 * (x - p) * (x - q)

    return c + Fraction(p, 6) * (slope(0) + 4 * slope(Fraction(p, 2)) + slope(p))
