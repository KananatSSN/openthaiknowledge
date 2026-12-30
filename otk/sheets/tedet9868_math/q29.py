"""ข้อ 29 — The overlap is 3 wide and 3 shorter than the sheet.

``check`` measures the overlap on a turned grid; s is the sum of the overlaps."""
from fractions import Fraction

PARAMS = {'s': 1800}
ANSWER = 18
VARIANTS = [{'s': 2400}]


def solve(s=1800):
    one = Fraction(s, 40)
    return one / 3 + 3


def check(s=1800):
    # the shift is half the diagonal of a 6 by 6 square: 3 along each side
    for long in range(4, 200):
        a = {(x, y) for x in range(6) for y in range(long)}
        b = {(x + 3, y + 3) for x, y in a}
        if 40 * len(a & b) == s:
            return long

