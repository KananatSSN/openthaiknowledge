"""ข้อ 10 — (100 ÷ ½ + 17) ÷ ⅓ = 217 × 3 = 651, about 650.

The answer is the value to the nearest ten. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'add': 17}
ANSWER = 650
VARIANTS = [{'add': 20}, {'add': 3}, {'add': 50}]


def solve(add=17):
    v = (Fraction(1) / Fraction(1, 100) / Fraction(1, 2) + add) / Fraction(1, 3)
    return int((v + 5) // 10 * 10)


def check(add=17):
    v = ((1 / 0.01) / 0.5 + add) / (1 / 3)
    return int(round(v / 10) * 10)
