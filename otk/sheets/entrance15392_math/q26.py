"""ข้อ 26 — 3ⁿaₙ/bₙ = 4·C(2n, n + 2)/C(2n, n) = 4n(n − 1)/((n + 1)(n + 2)) → 4.

``check`` computes the coefficients for a large n."""
from fractions import Fraction as F
from math import comb

PARAMS = {'j': 2}                               # aₙ is the coefficient of x^(n + j)
ANSWER = 4
VARIANTS = [{'j': 1}]
TOL = 0.01


def solve(j=2):
    return 2 ** j


def check(j=2):
    n = 2000
    a = comb(2 * n, n + j) * 2 ** (n + j)
    b = comb(2 * n, n) * 2 ** n * 3 ** n
    return float(F(3 ** n * a, b))
