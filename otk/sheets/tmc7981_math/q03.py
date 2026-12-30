"""ข้อ 3 — π is irrational, √4 = 2, √(n²) = |n| is irrational for n = √2, and x² ≥ 0 > −1: only the last statement holds.

``check`` tests the statements on examples written as squares; c is the bound −1."""
from math import isqrt, pi

PARAMS = {'c': -1}
ANSWER = 1
VARIANTS = [{'c': 1}]


def solve(c=-1):
    return 1 if c <= 0 else 0


def check(c=-1):
    # a number ≥ 0 is given by its square s; it is rational when s is a square (s whole)
    irrational = all(isqrt(n) ** 2 != n for n in range(2, 50))
    root_of_square = all(isqrt(s) ** 2 == s for s in range(1, 50))      # √(n²) = n for n = √s
    return sum((abs(pi - 3.14) < 1e-9, irrational, root_of_square, all((k / 10) ** 2 >= c for k in range(-50, 51))))
