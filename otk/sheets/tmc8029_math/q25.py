"""ข้อ 25 — a + b = −28 and ab = 4: (a + b + a² + b²)/(ab) = (−28 + 784 − 8)/4 = 187.

``check`` computes the roots; c is the 8."""
from fractions import Fraction
from math import sqrt

PARAMS = {'c': 8}
ANSWER = 187
TOL = 1e-6
VARIANTS = [{'c': 16}]


def solve(c=8):
    p = Fraction(c, 2)
    return (-28 + 784 - 2 * p) / p


def check(c=8):
    r = sqrt(56 * 56 - 8 * c)
    b = (-56 - r) / 4
    a = c / 2 / b
    return (1 + b) / a + (1 + a) / b

