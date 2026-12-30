"""ข้อ 10 — (3000 + x)/(4000 + 2x) = 5/8 gives x = 2000, so Santisuk got 4000 baht.

``check`` tries the amounts; total is the 7000."""
from fractions import Fraction

PARAMS = {'total': 7000}
ANSWER = 4000
VARIANTS = [{'total': 3500}]


def solve(total=7000):
    a, b = Fraction(3 * total, 7), Fraction(4 * total, 7)
    return 2 * (8 * a - 5 * b) / (2 * 5 - 8)


def check(total=7000):
    a, b = total * 3 // 7, total * 4 // 7
    for x in range(1, 10 * total):
        if 8 * (a + x) == 5 * (b + 2 * x):
            return 2 * x

