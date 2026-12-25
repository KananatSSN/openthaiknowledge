"""ข้อ 36 — (5² − 5⁻²)·a₁a₂…aₙ telescopes to 5^(2ⁿ⁺¹) − 5^(−2ⁿ⁺¹), so the limit is 25 − 1/25 = 24.96.

The 5 is ``b``. ``check`` uses exact fractions at n = 5."""
from fractions import Fraction

PARAMS = {'b': 5}
ANSWER = Fraction(624, 25)
TOL = 1e-9
VARIANTS = [{'b': 2}, {'b': 3}, {'b': 10}]


def solve(b):
    return b * b - Fraction(1, b * b)


def check(b):
    a = lambda n: Fraction(b) ** 2 ** n + Fraction(1, b ** 2 ** n)
    product = Fraction(1)
    for n in range(1, 6):
        product *= a(n)
    return float(a(6) / product)
