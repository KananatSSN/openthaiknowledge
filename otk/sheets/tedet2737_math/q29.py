"""ข้อ 29 — 660.33 ÷ 1.8 + 273.15 = 366.85 + 273.15.

``check`` goes by the marks of water; f is 100 times the temperature."""
from fractions import Fraction

PARAMS = {'f': 69233}
ANSWER = 640
VARIANTS = [{'f': 49433}]


def solve(f=69233):
    return (Fraction(f, 100) - 32) / Fraction(9, 5) + Fraction(27315, 100)


def check(f=69233):
    share = Fraction(f - 3200, 21200 - 3200)            # from freezing to boiling
    return Fraction(5463, 20) + 100 * share

