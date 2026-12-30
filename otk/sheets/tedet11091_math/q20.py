"""ข้อ 20 — 50, 60 and 80 m.

``check`` uses the roll day by day; r is what is left."""
from fractions import Fraction

PARAMS = {'r': 30}
ANSWER = 80
VARIANTS = [{'r': 46}]


def solve(r=30):
    return (r + 10) * Fraction(5, 4) * Fraction(6, 5) * Fraction(4, 3)


def check(r=30):
    for x in range(4, 9999, 4):
        left = x - x // 4
        if left % 6 == 0:
            left -= left // 6
            if left % 5 == 0 and left - left // 5 - 10 == r:
                return x

