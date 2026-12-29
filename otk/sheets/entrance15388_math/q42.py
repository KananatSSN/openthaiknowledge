"""ข้อ 42 — 385 + 55 logₐ x = 110.

``check`` adds the logarithms for a = 3 and tries exponents."""
from math import log

PARAMS = {'total': 110}
ANSWER = -5                                     # the exponent of a
VARIANTS = [{'total': 385}, {'total': 660}]


def solve(total=110):
    return (total - 385) / 55


def check(total=110):
    a = 3
    return next(e / 4 for e in range(-60, 61)
                if abs(sum(k * log(a ** k * a ** (e / 4), a) for k in range(1, 11)) - total) < 1e-6)
