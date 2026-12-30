"""ข้อ 2 — Steps of 6 from −2.

``check`` tries whole steps; r is the point R."""
from fractions import Fraction

PARAMS = {'r': 10}
ANSWER = 16
VARIANTS = [{'r': 8}]


def solve(r=10):
    return r + Fraction(r + 2, 2)


def check(r=10):
    return next(-2 + 3 * d for d in range(1, 100) if -2 + 2 * d == r)

