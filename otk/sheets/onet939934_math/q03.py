"""ข้อ 3 — (9 + √3)² = 84 + 18√3.

``check`` compares decimals."""
from math import sqrt

PARAMS = {'whole': 84}
ANSWER = 4
VARIANTS = [{'whole': 31}]                      # √(31 + 18√3) is none of them
OPTIONS = ((4, 3), (5, 2), (6, 2), (9, 1), (10, 1))


def solve(whole=84):
    for i, (p, q) in enumerate(OPTIONS, 1):
        if (p * p + 3 * q * q, 2 * p * q) == (whole, 18):
            return i
    return 0


def check(whole=84):
    v = sqrt(whole + 18 * sqrt(3))
    return sum(i for i, (p, q) in enumerate(OPTIONS, 1) if abs(p + q * sqrt(3) - v) < 1e-9)
