"""ข้อ 10 — x³ = 1/3, so the series is geometric with ratio −1/3: 1/(1 + 1/3) = 3/4.

x = 1/∛c. ``check`` adds 200 terms in floating point."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = Fraction(3, 4)
TOL = 1e-9
VARIANTS = [{'c': 2}, {'c': 9}, {'c': 4}]


def solve(c=3):
    return Fraction(c, c + 1)


def check(c=3):
    x = c ** (-1 / 3)
    return sum((-1) ** n * x ** (3 * n) for n in range(200))
