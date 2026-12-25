"""ข้อ 41 — the top is 3n(1 + 4 + … + n²) ≈ n⁴ and the bottom ≈ n⁴/4: 4.

3 is ``c``. ``check`` adds the terms for large n."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = 4
TOL = 1e-4
VARIANTS = [{'c': 1}, {'c': 6}, {'c': -5}]


def solve(c):
    return Fraction(4 * c, 3)


def check(c):
    f = lambda n: sum(c * k * k * n for k in range(1, n + 1)) / sum(k ** 3 for k in range(1, n + 1))
    return 2 * f(4000) - f(2000)
