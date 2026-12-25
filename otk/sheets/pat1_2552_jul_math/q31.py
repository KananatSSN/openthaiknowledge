"""ข้อ 31 — 1/(n⁴ − n²) = 1/(n² − 1) − 1/n², and Σ 1/(n² − 1) = ¾, so the sum is ¾ − A.

The answer is the number that A is taken from. The sums start at n = ``m``. ``check`` adds both series."""
import math
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = Fraction(3, 4)
TOL = 1e-6
VARIANTS = [{'m': 3}, {'m': 5}, {'m': 10}]


def solve(m):
    return (Fraction(1, m - 1) + Fraction(1, m)) / 2


def check(m):
    f = lambda top: math.fsum(1 / n ** 2 + 1 / (n ** 4 - n ** 2) for n in range(m, top + 1))
    return 2 * f(40000) - f(20000)
