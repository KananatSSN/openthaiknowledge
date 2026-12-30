"""ข้อ 3 — 76/60 and 78/60: 77/60 lies between. The answer is the option number.

``check`` compares exact fractions; g is the 13 of กล้า."""
from fractions import Fraction

PARAMS = {'g': 13}
ANSWER = 2
VARIANTS = [{'g': 14}]


def solve(g=13):
    limit = 6 * g
    good = [k for k, v in enumerate((66, 77, 82, 88), 1) if 76 < v < limit]
    return good[0] if len(good) == 1 else tuple(good)


def check(g=13):
    low, high = 1 + Fraction(4, 15), Fraction(g, 10)
    good = tuple(k for k, v in enumerate((Fraction(11, 10), Fraction(77, 60), Fraction(41, 30), Fraction(22, 15)), 1) if low < v < high)
    return good[0] if len(good) == 1 else good

