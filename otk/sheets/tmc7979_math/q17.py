"""ข้อ 17 — AE : EC = 75 : 45 = 5 : 3, so ABC = 75 · (8/5)² = 192.

``check`` adds the parts with coordinates; ced is the 45."""
from fractions import Fraction

PARAMS = {'ced': 45}
ANSWER = 192
VARIANTS = [{'ced': 25}]


def solve(ced=45):
    return 75 * Fraction(75 + ced, 75) ** 2


def check(ced=45):
    # A(0, 0), D(75, 0), E(0, 2), C on the line AE, B on the line AD
    c = 2 + Fraction(2 * ced, 75)                           # area CED = 75 · (c − 2)/2
    b = 75 * c / 2                                          # DE parallel to BC
    return b * c / 2

