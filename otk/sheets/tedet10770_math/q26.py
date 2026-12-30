"""ข้อ 26 — 273 cm are left.

``check`` tries the overlap; t is the final length."""
from fractions import Fraction

PARAMS = {'t': 255}
ANSWER = 9
VARIANTS = [{'t': 251}]


def solve(t=255):
    return ((156 + 132 + 180) * Fraction(7, 12) - t) / 2


def check(t=255):
    left = [x - x // 12 * 5 for x in (156, 132, 180)]
    return next(d for d in range(1, 77) if sum(left) - d - d == t)

