"""ข้อ 6 — a : b = b² : a² gives a³ = b³, so a = b and (2a)³/(4a³) = 2.

(a + b)³/(a(kb)²). ``check`` finds a from b numerically and substitutes."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 2
VARIANTS = [{'k': 1}, {'k': 4}, {'k': 3}]


def solve(k=2):
    return Fraction(8, k * k)


def check(k=2):
    b = 5
    a = next(a for a in range(1, 50) if a * a * a == b * b * b)
    return Fraction((a + b) ** 3, a * (k * b) ** 2)
