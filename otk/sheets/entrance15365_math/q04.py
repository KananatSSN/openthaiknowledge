"""ข้อ 4 — the tail is (1/10)ⁿ/(9/10) = (1/9) · 10^(1 − n).

``check`` tries n with exact fractions."""
from fractions import Fraction as F

PARAMS = {'power': 5}
ANSWER = 6
VARIANTS = [{'power': 3}, {'power': 8}]


def solve(power=5):
    return power + 1


def check(power=5):
    whole = F(10, 9)
    return next(n for n in range(1, 50) if whole - sum(F(1, 10 ** (k - 1)) for k in range(1, n + 1)) == F(1, 9 * 10 ** power))
