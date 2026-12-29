"""ข้อ 25 — 729(1/9 + 2/27 + 4/81 + 8/243 + 16/729) = 81 + 54 + 36 + 24 + 16.

``solve`` uses the geometric sum; ``check`` adds the fractions."""
from fractions import Fraction

PARAMS = {'n': 6}                               # 3ⁿ·Aₙ
ANSWER = 211
VARIANTS = [{'n': 5}]


def solve(n=6):
    return 3 ** (n - 1) - 2 ** (n - 1)


def check(n=6):
    return int(3 ** n * sum(Fraction(2 ** (k - 2), 3 ** k) for k in range(2, n + 1)))
