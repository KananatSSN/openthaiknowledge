"""ข้อ 27 — with a = 2b, the focal distance is c = √(a² − a²/4) = (√3/2)a, so aₙ = (√3/2)aₙ₋₁: a geometric series
with sum 2/(1 − √3/2) = 4/(2 − √3) = 8 + 4√3.

a₁ and the ratio k = a/b. ``check`` iterates the ellipses (each vertex at the last one's focus) and adds 3000 terms."""
import math
from fractions import Fraction

PARAMS = {'a1': 2, 'k': 2}
ANSWER = 8 + 4 * math.sqrt(3)
TOL = 1e-9
VARIANTS = [{'k': Fraction(5, 3)}, {'a1': 1}, {'a1': 3, 'k': Fraction(5, 4)}]


def solve(a1=2, k=2):
    r = math.sqrt(1 - 1 / k ** 2)
    return a1 / (1 - r)


def check(a1=2, k=2):
    total, a = 0.0, float(a1)
    for _ in range(3000):
        total += a
        b = a / float(k)
        a = math.sqrt(a * a - b * b)            # the next vertex is this ellipse's focus
    return total
