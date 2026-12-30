"""ข้อ 11 — 2√3(m + n) + (n − m − 2) = 0, so n = 1 and m = −1.

``check`` searches the fractions; c is the 2."""
from fractions import Fraction
from math import sqrt

PARAMS = {'c': 2}
ANSWER = 2
VARIANTS = [{'c': 6}]


def solve(c=2):
    return Fraction(c * c, 2)


def check(c=2):
    out = set()
    for i in range(-24, 0):
        for j in range(1, 25):
            m, n = i / 4, j / 4
            if abs(sqrt(3) * 2 * n + abs(m) - c + sqrt(3) * 2 * m + abs(n)) < 1e-9:
                out.add(m * m + n * n)
    return out.pop() if len(out) == 1 else None

