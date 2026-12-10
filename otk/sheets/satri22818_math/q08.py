"""ข้อ 8 — the two circles lie along a diameter of the big one, so its diameter is 2.0 + 2.6 = 4.6: 3.14(2.3² − 1² − 1.3²) = 8.164.

The answer is the shaded area with π = 3.14. Diameters are in millimetres. ``check`` takes the outer circle from the touching chain."""

from fractions import Fraction

PARAMS = {'d1': 20, 'd2': 26}
ANSWER = 8.164
VARIANTS = [{'d1': 30}, {'d2': 40}, {'d1': 10, 'd2': 10}]
TOL = 1e-9


def solve(d1=20, d2=26):
    R = Fraction(d1 + d2, 20)
    return float(Fraction(314, 100) * (R * R - Fraction(d1, 20) ** 2 - Fraction(d2, 20) ** 2))


def check(d1=20, d2=26):
    r1, r2 = d1 / 20, d2 / 20
    R = (2 * r1 + 2 * r2) / 2
    return round(3.14 * R * R - 3.14 * r1 * r1 - 3.14 * r2 * r2, 9)
