"""ข้อ 49 — L₂: 5x + y = 7 and L₃: x − 5y + 3 = 0; the vertices (−3, 0), (1, 2), (16/13, 11/13) give 33/13.

``check`` uses the right angle at the foot of A on L₂; k is the constant of L₁."""
from fractions import Fraction
from math import sqrt

PARAMS = {'k': 3}
ANSWER = 33 / 13
VARIANTS = [{'k': 5}]


def solve(k=3):
    A = (Fraction(-k), Fraction(0))
    # L₁ and L₂: x − 2y = −k, 5x + y = 7
    P = (Fraction(14 - k, 11), Fraction(7 + 5 * k, 11))
    # L₃: x − 5y = −k
    F = (Fraction(35 - k, 26), Fraction(7 + 5 * k, 26))
    return float(abs((P[0] - A[0]) * (F[1] - A[1]) - (F[0] - A[0]) * (P[1] - A[1])) / 2)


def check(k=3):
    leg = abs(5 * -k - 7) / sqrt(26)
    x = (14 - k) / 11
    long_side = sqrt((x + k) ** 2 + (7 - 5 * x) ** 2)
    return leg * sqrt(long_side ** 2 - leg ** 2) / 2
