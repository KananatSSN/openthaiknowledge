"""ข้อ 5 — 7.5² + 10² = 12.5², so BC is the diameter and OA = 6.25.

``check`` finds the centre with coordinates; k enlarges the triangle."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = Fraction(25, 4)
VARIANTS = [{'k': 2}]


def solve(k=1):
    return Fraction(25, 4) * k


def check(k=1):
    c, a, b = Fraction(15, 2) * k, Fraction(25, 2) * k, Fraction(10) * k     # AB, BC, CA
    # abc/(4 · area), area by Heron
    s = (a + b + c) / 2
    area2 = s * (s - a) * (s - b) * (s - c)
    r2 = (a * b * c) ** 2 / (16 * area2)
    return next(Fraction(n, 4) for n in range(1, 200) if Fraction(n, 4) ** 2 == r2)

