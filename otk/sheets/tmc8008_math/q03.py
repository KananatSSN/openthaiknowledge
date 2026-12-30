"""ข้อ 3 — T = 3⁹/9³ = 3³ = 27, which lies in 18 < T ≤ 27.

``check`` adds the fractions; a is the 9 in 9⁻³."""
from fractions import Fraction

PARAMS = {'a': 9}
ANSWER = 27
VARIANTS = [{'a': 27}]


def solve(a=9):
    return 3 ** 9 / a ** 3


def check(a=9):
    return float(sum(Fraction(1, a ** 3) for _ in range(3)) / sum(Fraction(1, 3 ** 9) for _ in range(3)))

