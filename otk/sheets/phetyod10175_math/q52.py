"""ข้อ 52 — By the cube roots of 1 the sum is (2²⁰⁰³ − 2)/3 = (2/3)(2²⁰⁰² − 1), so k = 2/3.

``check`` adds the binomial coefficients exactly."""
from fractions import Fraction
from math import comb

PARAMS = {'n': 2003}
ANSWER = 2 / 3
VARIANTS = [{'n': 4}]


def solve(n=2003):
    # 2cos((n − 2)π/3) by n mod 6
    extra = (-1, 1, 2, 1, -1, -2)[n % 6]
    return float(Fraction(2 ** n + extra, 3) / (2 ** (n - 1) - 1))


def check(n=2003):
    return float(Fraction(sum(comb(n, k) for k in range(1, n + 1, 3)), 2 ** (n - 1) - 1))
