"""ข้อ 35 — b = (8·65 − 32·16)/(8·140 − 32²) = 1/12 and ŷ = 2 + (8 − 4)/12 = 7/3 ≈ 2.33.

``x`` and ``sxy`` are the 8 and 65. ``check`` solves the normal equations."""
from fractions import Fraction

PARAMS = {'x': 8, 'sxy': 65}
ANSWER = Fraction(7, 3)
VARIANTS = [{'x': 4}, {'x': 0}, {'sxy': 70}]


def solve(x, sxy):
    b = Fraction(sxy - 8 * 4 * 2, 140 - 8 * 16)
    return 2 + b * (x - 4)


def check(x, sxy):
    # 16 = 8a + 32b and sxy = 32a + 140b
    d = 8 * 140 - 32 * 32
    a, b = Fraction(16 * 140 - 32 * sxy, d), Fraction(8 * sxy - 32 * 16, d)
    assert 8 * a + 32 * b == 16 and 32 * a + 140 * b == sxy
    return a + b * x
