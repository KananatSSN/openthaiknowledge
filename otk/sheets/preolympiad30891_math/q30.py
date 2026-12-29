"""ข้อ 30 — Multiply x²/3 − 3x + 1 by 3: x² − 9x + 3, so (a, b, c) = (1, −9, 3).

x³/k + mx² + nx = (1/k)x(ax² + bx + c). ``check`` recovers the quadratic from three values."""
from fractions import Fraction

PARAMS = {'k': 3, 'm': -3, 'n': 1}
ANSWER = (1, -9, 3)
VARIANTS = [{'k': 2}, {'m': 4, 'n': -5}, {'k': 5, 'm': 1, 'n': 2}]


def solve(k=3, m=-3, n=1):
    return (1, k * m, k * n)


def check(k=3, m=-3, n=1):
    def quad(x):
        return (Fraction(x ** 3, k) + m * x * x + n * x) * k / x

    y1, y2, y3 = quad(1), quad(2), quad(3)
    a = (y3 - 2 * y2 + y1) / 2
    b = y2 - y1 - 3 * a
    return (a, b, y1 - a - b)
