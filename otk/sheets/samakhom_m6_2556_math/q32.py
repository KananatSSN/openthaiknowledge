"""ข้อ 32 — M = 2(1/51 + … + 1/100) and N = (2/151)(1/51 + … + 1/100): the ratio is 151.

``n`` is the 50. ``check`` adds the fractions."""
from fractions import Fraction

PARAMS = {'n': 50}
ANSWER = 151
VARIANTS = [{'n': 1}, {'n': 7}, {'n': 20}]


def solve(n):
    return 3 * n + 1


def check(n):
    M = sum(Fraction(1, k * (2 * k - 1)) for k in range(1, n + 1))
    N = sum(Fraction(1, k * (3 * n + 1 - k)) for k in range(n + 1, 2 * n + 1))
    return M / N
