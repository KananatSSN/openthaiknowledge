"""ข้อ 25 — 9 · 6.5 + 10 · 7 + 20 · 8 + 8.5 more.

``check`` goes kilometre by kilometre; d is the distance in tenths of a kilometre."""
from fractions import Fraction

PARAMS = {'d': 407}
ANSWER = 332
VARIANTS = [{'d': 417}]


def solve(d=407):
    km = -(-d // 10)
    assert km > 40
    return 35 + 9 * Fraction(13, 2) + 10 * 7 + 20 * 8 + (km - 40) * Fraction(17, 2)


def check(d=407):
    baht, km = 35, 1
    while 10 * km < d:
        km += 1
        baht += 6.5 if km <= 10 else 7 if km <= 20 else 8 if km <= 40 else 8.5
    return baht

