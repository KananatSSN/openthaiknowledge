"""ข้อ 24 — (π − 2) + 0 + 2 + 1 = π + 1 ≈ 4.14, in 4 ≤ x < 5.

``check`` evaluates the functions; a is the first number 2."""
from math import acos, asin, cos, floor, pi, sin

PARAMS = {'a': 2}
ANSWER = 4
VARIANTS = [{'a': 4}]


def solve(a=2):
    return floor((pi - a if a > pi / 2 else a) + 3)


def check(a=2):
    x = asin(sin(a)) + asin(sin(0)) + acos(cos(2)) + acos(cos(1))
    return next(n for n in range(10) if n <= x < n + 1)
