"""ข้อ 3 — x⁶ − 3x⁴ + x² − 3 = (x⁴ + 1)(x² − 3) < 0, so |x| < √3: only (−1, 0) lies inside.

``c`` is the 3. The answer lists the intervals that fit. ``check`` tests points in 50ths."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = (3,)
VARIANTS = [{'c': 4}, {'c': 9}, {'c': Fraction(1, 2)}]
INTERVALS = ((-3, -2), (-2, -1), (-1, 0), (1, 2))


def solve(c):
    return tuple(i for i, (a, b) in enumerate(INTERVALS, 1) if max(a * a, b * b) <= c)


def check(c):
    fits = lambda x: x * x * (x ** 4 - c * x * x + 1) < c
    return tuple(i for i, (a, b) in enumerate(INTERVALS, 1) if all(fits(a + Fraction(k, 50)) for k in range(1, 50)))
