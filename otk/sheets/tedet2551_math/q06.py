"""ข้อ 6 — −4x − 11/2.

``check`` finds a and b from two values of x; k is the 6."""
from fractions import Fraction

PARAMS = {'k': 6}
ANSWER = 22
VARIANTS = [{'k': 9}]


def solve(k=6):
    return (-2 - Fraction(k, 3)) * (Fraction(1, 2) - k)


def check(k=6):
    f = lambda x: (-2 * x + Fraction(1, 2)) - k * (Fraction(x, 3) + 1)
    return (f(1) - f(0)) * f(0)

