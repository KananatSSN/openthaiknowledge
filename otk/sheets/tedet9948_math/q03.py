"""ข้อ 3 — (2²⁰ − 2¹⁹)/2¹⁴.

``check`` computes the number; d is the 128."""
from fractions import Fraction

PARAMS = {'d': 128}
ANSWER = 5
VARIANTS = [{'d': 256}]


def solve(d=128):
    return 19 - 2 * (d.bit_length() - 1)


def check(d=128):
    x = Fraction(1024 ** 2 - 8 * 256 ** 2, d * d)
    return next(n for n in range(60) if 2 ** n == x)

