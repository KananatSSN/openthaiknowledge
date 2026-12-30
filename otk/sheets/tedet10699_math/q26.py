"""ข้อ 26 — The upper part of 45 cm takes 18 minutes and the lower part 39.

``check`` compares the base areas; m is the 6 minutes after the bend."""
from fractions import Fraction

PARAMS = {'m': 6}
ANSWER = 13
VARIANTS = [{'m': 3}]


def solve(m=6):
    upper = 105 / Fraction(7, 9) - 90
    return 6 * 39 / (m * upper / 15)


def check(m=6):
    low, up = Fraction(39, 90), Fraction(m, 15)  # base areas for one unit of water a minute
    height = Fraction(105 * 9, 7)
    return 6 * (low * 90) / (up * (height - 90))

