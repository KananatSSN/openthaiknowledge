"""ข้อ 73 — △ABC ~ △ADB with BC : DB = 5 : 3, so the area ratio is 25/9.

``check`` finds AD = BD²/DC and compares bases on AC."""
from fractions import Fraction

PARAMS = {'bd': 3, 'dc': 4}
ANSWER = Fraction(25, 9)
VARIANTS = [{'bd': 5, 'dc': 12}, {'bd': 4, 'dc': 3}, {'bd': 1, 'dc': 2}]


def solve(bd=3, dc=4):
    return Fraction(bd * bd + dc * dc, bd * bd)


def check(bd=3, dc=4):
    ad = Fraction(bd * bd, dc)
    return (ad + dc) / ad
