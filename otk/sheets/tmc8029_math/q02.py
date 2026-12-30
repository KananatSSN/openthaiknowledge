"""ข้อ 2 — The left side is 2/x, so x = 128.

``check`` adds the fractions; right is the 64."""
from fractions import Fraction

PARAMS = {'right': 64}
ANSWER = 128
VARIANTS = [{'right': 16}]


def solve(right=64):
    return 2 * right


def check(right=64):
    return next(x for x in range(1, 10000) if sum(Fraction(1, k * x) for k in (1, 2, 4, 8, 16, 32, 32)) == Fraction(1, right))

