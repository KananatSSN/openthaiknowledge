"""ข้อ 11 — The difference M − N is compared with N: 100(M − N)/N per cent.

``check`` raises N by each option and looks which one gives M; m and n are sample numbers."""
from fractions import Fraction

PARAMS = {'m': 50, 'n': 40}
ANSWER = 25
VARIANTS = [{'m': 100, 'n': 1}]


def solve(m=50, n=40):
    return Fraction(100 * (m - n), n)


def check(m=50, n=40):
    values = (Fraction(100 * (m - n), m), Fraction(100 * (m - n), n), Fraction(m - n, 100 * m), Fraction(m - n, 100 * n), Fraction(100 * m, n))
    for v in values:
        if n + n * v / 100 == m:
            return v

