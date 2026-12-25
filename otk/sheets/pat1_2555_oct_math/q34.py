"""ข้อ 34 — aₙ = n(n + 1) and bₙ = n(n + 1)(n + 2)/3, so (n + 1)/bₙ = 3/(n(n + 2)) and the sum is (3/2)(1 + ½) = 2.25.

2 is ``d``: aₙ = d + 2d + … + nd. ``check`` adds the terms and the size of what is left."""
from fractions import Fraction

PARAMS = {'d': 2}
ANSWER = Fraction(9, 4)
TOL = 1e-6
VARIANTS = [{'d': 1}, {'d': 3}, {'d': 9}]


def solve(d):
    return Fraction(2, d) * Fraction(9, 4)


def check(d):
    a = b = total = 0
    N = 20000
    for n in range(1, N + 1):
        a += d * n
        b += a
        total += (n + 1) / b
    return total + 6 / (d * (N + 1.5))                    # the rest is about ∫ 6/(d·x²)
