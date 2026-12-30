"""ข้อ 25 — 12 and 6 girls, 14 boys.

``check`` tries both numbers; g is the number of girls."""
from fractions import Fraction

PARAMS = {'g': 56}
ANSWER = 36
VARIANTS = [{'g': 59}]


def solve(g=56):
    five = Fraction(g - 8 - 16 - 14, 3)
    return (110 - g - 12 - 7 - 11 - 10) + (10 + 2 * five)


def check(g=56):
    good = []
    for a in range(60):
        for five in range(60):
            four = five + five
            if 8 + 16 + 14 + four + five == g and 20 + 23 + 25 + (10 + four) + (a + five) == 110:
                good.append(a + 10 + four)
    return good[0] if len(good) == 1 else None

