"""ข้อ 17 — The slanted line has the slope 7/6; the shaded legs are 23/7 and 23/6 cells and the area is 529/84 cells.

With a whole number for the area of one cell the smallest whole area is T = 529 (option C). ``check`` adds the area
in thin strips; low is how many cells the lower edge is above AB."""
from fractions import Fraction

PARAMS = {'low': 2}
ANSWER = 529
VARIANTS = [{'low': 1}]


def solve(low=2):
    x = 1 + Fraction(6 * low, 7)
    a = (6 - x) * (Fraction(35, 6) - low) / 2
    return a.numerator


def check(low=2):
    # the height over the lower edge is linear, so the middle of every strip is exact
    left = 1 + Fraction(6 * low, 7)
    n, area = 10, Fraction(0)
    w = (6 - left) / n
    for i in range(n):
        area += w * ((left + w * (i + Fraction(1, 2)) - 1) * Fraction(7, 6) - low)
    cell = 1
    while (cell * area).denominator != 1:
        cell += 1
    return int(cell * area)

