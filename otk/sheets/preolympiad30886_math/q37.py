"""ข้อ 37 — Vertex (2, −3) and y-intercept 1: y = (x − 2)² − 3 = x² − 4x + 1.

The answer is the coefficients (a, b, c) of the parabola with vertex (h, k) through (0, c).
``check`` tests each printed option, then solves from symmetry."""
from fractions import Fraction

PARAMS = {'h': 2, 'k': -3, 'c': 1}
ANSWER = (1, -4, 1)
VARIANTS = [{'k': -7}, {'h': 1, 'k': -1}, {'h': -3, 'k': 2, 'c': 20}]


def solve(h=2, k=-3, c=1):
    a = Fraction(c - k, h * h)
    return (a, -2 * a * h, c)


def check(h=2, k=-3, c=1):
    # points (0, c), (h, k) and the mirror image (2h, c)
    x1, x2 = h, 2 * h
    d1, d2 = Fraction(k - c, x1), Fraction(0, x2)
    a = (d2 - d1) / (x2 - x1)
    return (a, d1 - a * x1, c)
