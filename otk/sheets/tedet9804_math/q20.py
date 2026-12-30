"""ข้อ 20 — The common part is 30 cm².

``check`` tries the areas; a is the 80 cm²."""
from fractions import Fraction

PARAMS = {'a': 80}
ANSWER = 42
VARIANTS = [{'a': 160}]


def solve(a=80):
    return Fraction(3, 8) * a / Fraction(5, 7)


def check(a=80):
    return next(b for b in range(1, 10000) if 5 * b * 8 == 3 * a * 7)

