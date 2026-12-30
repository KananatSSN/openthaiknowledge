"""ข้อ 22 — 2,400 − 768 − 120 = 1,512 kg, 5/9 of it is 840.

``check`` tries the amount of cooking waste; g is the 20 percent."""
from fractions import Fraction

PARAMS = {'g': 20}
ANSWER = 120
VARIANTS = [{'g': 65}]


def solve(g=20):
    may = 20 * (100 + g)
    return (may * Fraction(68, 100) - 120) * Fraction(5, 9) - 720


def check(g=20):
    may = 2000 + 2000 * g // 100
    for cook in range(5, 5000, 5):
        if Fraction(32 * may, 100) + cook + (2000 * 4 // 100 + 40) + cook * 4 // 5 == may:
            return cook - 2000 * 36 // 100
    return None

