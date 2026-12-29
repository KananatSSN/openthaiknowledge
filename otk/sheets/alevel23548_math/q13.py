"""ข้อ 13 — r³ = 64, so r = 4; (5a₁)² · 64 = 256 gives a₁ = 2/5 and a₃ = 32/5.

``check`` searches the ratio and the first term; prod is the product of the two sums."""
from fractions import Fraction
from math import sqrt

PARAMS = {'prod': 256}
ANSWER = 32 / 5
VARIANTS = [{'prod': 1024}]


def solve(prod=256):
    return sqrt(prod / 64) / 5 * 16


def check(prod=256):
    for r in range(1, 20):
        for n in range(1, 400):
            a = Fraction(n, 20)
            t = [a * r ** k for k in range(5)]
            if t[3] + t[4] == 64 * (t[0] + t[1]) and (t[0] + t[1]) * (t[3] + t[4]) == prod:
                return float(t[2])
    raise ValueError('no solution')
