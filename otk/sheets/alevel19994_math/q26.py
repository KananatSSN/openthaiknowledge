"""ข้อ 26 — 256A = 256 + 128 + … + 1 = 2⁹ − 1 = 511.

``check`` adds the fractions."""
from fractions import Fraction

PARAMS = {'last': 256}
ANSWER = 511
VARIANTS = [{'last': 64}, {'last': 128}, {'last': 1024}]


def solve(last=256):
    return 2 * last - 1


def check(last=256):
    total, n = Fraction(0), 1
    while n <= last:
        total += Fraction(1, n)
        n *= 2
    return last * total
