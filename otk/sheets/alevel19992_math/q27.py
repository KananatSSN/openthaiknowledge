"""ข้อ 27 — The terms 7 to 15 are nine terms around a₁₁ = 35 + 2·2 = 39, so their sum is 9 · 39 = 351.

``check`` adds the terms."""
from fractions import Fraction

PARAMS = {'a9': 35, 'a17': 51}
ANSWER = 351
VARIANTS = [{'a9': 27}, {'a17': 75}, {'a9': 40, 'a17': 0}]


def solve(a9=35, a17=51):
    return 9 * (Fraction(3 * a9 + a17, 4))       # a₁₁ is a quarter of the way from a₉ to a₁₇


def check(a9=35, a17=51):
    d = Fraction(a17 - a9, 8)
    return sum(a9 + (n - 9) * d for n in range(7, 16))
