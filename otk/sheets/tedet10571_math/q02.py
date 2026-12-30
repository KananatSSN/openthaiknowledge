"""ข้อ 2 — 3²²(81 − 1)/240 = 3²¹.

``check`` computes the whole numbers; e is the exponent 13."""
from fractions import Fraction

PARAMS = {'e': 13}
ANSWER = 21
VARIANTS = [{'e': 10}]


def solve(e=13):
    return 2 * e - 5


def check(e=13):
    v = Fraction((3 ** e) ** 2 - 3 ** (2 * e - 4), 240)
    return next(n for n in range(99) if 3 ** n == v)

