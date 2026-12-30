"""ข้อ 9 — One packet holds 3/4 · 100/3 = 25 cm³; 22/7 · (6750 + 250) = 22000 cm³ make 880 packets, so 1760 baht.

``check`` fills packet by packet; h is the height of the first vessel."""
from fractions import Fraction

PARAMS = {'h': 30}
ANSWER = 1760
VARIANTS = [{'h': 58}]


def solve(h=30):
    return round(22 / 7 * (225 * h + 250) / 25) * 2


def check(h=30):
    left = Fraction(22, 7) * (15 * 15 * h + 5 * 5 * 10)
    one = Fraction(3, 4) * Fraction(5 * 5 * 4, 3)
    baht = 0
    while left >= one:
        left, baht = left - one, baht + 2
    assert left == 0
    return baht

