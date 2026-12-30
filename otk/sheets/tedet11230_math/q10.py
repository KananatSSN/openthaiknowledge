"""ข้อ 10 — 437/36 is about 12.1.

``check`` looks for the nearest number of lamps; r is the 990 kWh."""
from fractions import Fraction

PARAMS = {'r': 990}
ANSWER = 12
VARIANTS = [{'r': 840}]


def solve(r=990):
    return round(Fraction(r - 553, 36))


def check(r=990):
    return min(range(100), key=lambda k: abs(553 + 36 * k - r))

