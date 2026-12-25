"""ข้อ 22 — a right triangle has a diameter as a side: 3 diameters with 8 other points each, 24 of C(10, 3) = 120.

``n`` and ``d`` are the 10 points and 3 diameters. ``check`` places such points and tests the angles."""
import cmath
import math
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 10, 'd': 3}
ANSWER = Fraction(1, 5)
VARIANTS = [{'d': 5}, {'n': 6}, {'n': 8, 'd': 1}]


def solve(n, d):
    return Fraction(d * (n - 2), comb(n, 3))


def check(n, d):
    turns = [k / 40 for k in range(n - d)] + [k / 40 + 0.5 for k in range(d)]
    S = [cmath.exp(2j * math.pi * t) for t in turns]
    dot = lambda a, b, c: ((b - a) * (c - a).conjugate()).real
    right = sum(min(abs(dot(a, b, c)), abs(dot(b, a, c)), abs(dot(c, a, b))) < 1e-9 for a, b, c in combinations(S, 3))
    return Fraction(right, comb(n, 3))
