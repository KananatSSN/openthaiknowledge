"""ข้อ 18 — u = AB + AD/4 and v = AD + AB/3, so u − v/4 = (11/12)AB: AB = (12/11)u − (3/11)v.

``check`` solves with coordinates; k is the 3 in BM = MC/3. The answer lists the two coefficients."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = (12 / 11, -3 / 11)
VARIANTS = [{'k': 2}]


def solve(k=3):
    m = Fraction(1, k + 1)
    return float(1 / (1 - m / 3)), float(-m / (1 - m / 3))


def check(k=3):
    # A = (0, 0), B = (1, 0), C = (1, 1), D = (0, 1)
    u, v = (Fraction(1), Fraction(1, k + 1)), (Fraction(1, 3), Fraction(1))
    det = u[0] * v[1] - u[1] * v[0]
    return float(v[1] / det), float(-u[1] / det)
