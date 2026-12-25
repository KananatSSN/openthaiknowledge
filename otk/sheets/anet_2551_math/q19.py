"""ข้อ 19 — f(2) − f(1) = 40, so f(1) = 40, and f′(1) = 26: L goes through (2, 66).

``k`` is the 2 of f(2) = 2f(1). The answer lists the points on L. ``check`` adds up f′ with Simpson's rule."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = (2,)
VARIANTS = [{'k': Fraction(39, 19)}, {'k': Fraction(41, 21)}, {'k': Fraction(21, 11)}]
POINTS = ((2, 64), (2, 66), (3, 94), (3, 96))


def solve(k):
    first = 40 / Fraction(k - 1)
    return tuple(i for i, (x, y) in enumerate(POINTS, 1) if y == first + 26 * (x - 1))


def check(k):
    d = lambda x: 27 * x - 1 / (x * x)
    n = 1000
    rise = sum(d(1 + j / n) * (1 if j in (0, n) else 4 if j % 2 else 2) for j in range(n + 1)) / (3 * n)
    first = rise / float(k - 1)
    return tuple(i for i, (x, y) in enumerate(POINTS, 1) if abs(first + d(1) * (x - 1) - y) < 1e-6)
