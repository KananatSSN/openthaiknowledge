"""ข้อ 58 — x = −2 matches 2⁻⁴·3⁻¹·5¹ = 5/48, so x² = 4.

The right side is ``num``/``den``. ``solve`` reads the exponent of 2; ``check`` tries integers."""
from fractions import Fraction

PARAMS = {'num': 5, 'den': 48}
ANSWER = 4
VARIANTS = [{'num': 22500, 'den': 1}, {'num': 1, 'den': 2 ** 10 * 3 ** 4 * 5 ** 2}, {'num': 2 ** 14 * 3 ** 8 * 5 ** 10, 'den': 1}]


def solve(num=5, den=48):
    e, value = 0, Fraction(num, den)
    while value.numerator % 2 == 0:
        value, e = value / 2, e + 1
    while value.denominator % 2 == 0:
        value, e = value * 2, e - 1
    return Fraction(e - 8, 6) ** 2


def check(num=5, den=48):
    x = next(x for x in range(-9, 10) if Fraction(2) ** (6 * x + 8) * Fraction(3) ** (3 * x + 5)
             * Fraction(5) ** (3 * x + 7) == Fraction(num, den))
    return x * x
