"""ข้อ 13 — cos²x = (1 + cos 2x)/2, so a₄ = 2⁸/(2 · 8!) = 1/315.

``check`` squares the series exactly; n is the index of the coefficient."""
from fractions import Fraction
from math import factorial

PARAMS = {'n': 4}
ANSWER = 1 / 315
VARIANTS = [{'n': 3}]
TOL = 1e-12


def solve(n=4):
    return (-1) ** n * 2 ** (2 * n - 1) / factorial(2 * n)


def check(n=4):
    c = [Fraction((-1) ** k, factorial(2 * k)) for k in range(n + 1)]
    return float(sum(c[k] * c[n - k] for k in range(n + 1)))
