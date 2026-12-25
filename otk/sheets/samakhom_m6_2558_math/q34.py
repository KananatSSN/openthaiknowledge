"""ข้อ 34 — B = 3 + 9(1/4² + 1/5² + …) = 3π²/2 − 37/4 and 12A = 12·π²/8 = 3π²/2, so 12A − B = 37/4.

``c`` is the 3, with 4c²/3 = 12 before A. ``check`` adds both numerically."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = Fraction(37, 4)
TOL = 1e-5
VARIANTS = [{'c': 1}, {'c': 2}, {'c': 6}]


def solve(c):
    return c * c * sum(Fraction(1, n * n) for n in range(1, c + 1)) - c


def check(c):
    N = 20000
    A = sum(1 / k ** 2 for k in range(1, 2 * N, 2)) + 1 / (4 * N)
    # the whole part is n for x between c²/(n + 1)² and c²/n²
    B = sum(n * (c * c / n ** 2 - c * c / (n + 1) ** 2) for n in range(c, N))
    B += c * c * (2 / N - 1 / (2 * N * N))                # the rest, with t − ½ for the whole part of t
    return 4 * c * c / 3 * A - B
