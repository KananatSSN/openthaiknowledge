"""ข้อ 23 — EDC is 18/24 · 16/36 = 1/3 of ABC.

``check`` uses heights; s is the area of ABDE."""
from fractions import Fraction

PARAMS = {'s': 738}
ANSWER = 369
VARIANTS = [{'s': 600}]


def solve(s=738):
    part = Fraction(18, 24) * Fraction(16, 36)
    return s * part / (1 - part)


def check(s=738):
    # height 24 of A over BC gives height 18 of E
    whole, small = 36 * 24, 16 * 18
    return s * small / (whole - small)

