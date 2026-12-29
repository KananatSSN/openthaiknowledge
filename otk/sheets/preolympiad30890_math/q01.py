"""ข้อ 1 — 40000 + 500 + 2 + 0.05 + 0.0002 = 40,502.0502.

Digits at the places 10⁴, 10², 10⁰, 10⁻², 10⁻⁴. ``check`` builds the numeral as text."""
from fractions import Fraction

PARAMS = {'digits': (4, 5, 2, 5, 2)}
ANSWER = Fraction(405020502, 10_000)
VARIANTS = [{'digits': (1, 2, 3, 4, 5)}, {'digits': (9, 0, 7, 0, 1)}, {'digits': (6, 6, 1, 8, 3)}]


def solve(digits=(4, 5, 2, 5, 2)):
    return sum(d * Fraction(10) ** e for d, e in zip(digits, (4, 2, 0, -2, -4)))


def check(digits=(4, 5, 2, 5, 2)):
    a, b, c, d, e = digits
    return Fraction(f'{a}0{b}0{c}.0{d}0{e}')
