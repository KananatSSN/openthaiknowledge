"""ข้อ 24 — 2/(4n² − 1) = 1/(2n − 1) − 1/(2n + 1) adds to 1 and Σ(−1/3)ⁿ = −1/4, so the series converges to 5/4.

The form is c/(4n² − 1) − rⁿ. ``check`` adds partial sums and removes the 1/N error by comparing two of them."""
from fractions import Fraction

PARAMS = {'c': 2, 'r': Fraction(-1, 3)}
ANSWER = Fraction(5, 4)
TOL = 1e-6
VARIANTS = [{'c': 6}, {'r': Fraction(1, 2)}, {'c': 1, 'r': Fraction(-3, 4)}]


def solve(c, r):
    return Fraction(c, 2) - r / (1 - r)


def check(c, r):
    r = float(r)
    part = lambda N: sum(c / (4 * n * n - 1) - (r ** n if n < 400 else 0) for n in range(1, N + 1))
    return 2 * part(4000) - part(2000)
