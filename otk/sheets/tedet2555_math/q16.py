"""ข้อ 16 — e = 40, a = 16, b = 40, c = 4 and d = 5.

``check`` tries the size of the class; s is the 8 students of the second row."""
from fractions import Fraction

PARAMS = {'s': 8}
ANSWER = 87
VARIANTS = [{'s': 16}]


def solve(s=8):
    e = s * 5
    c = Fraction(e, 10)
    a = e - Fraction(e, 10) - s - Fraction(15 * e, 100) - c - Fraction(e, 20)
    return a + 100 * a / e - c - 5 + e


def check(s=8):
    for e in range(20, 400, 20):
        if 20 * e == 100 * s:
            rows = [p * e // 100 for p in (10, 20, 15, 10, 5)]
            a = e - sum(rows)
            b = 100 - 10 - 20 - 15 - 10 - 5
            return a + b - rows[3] - 5 + e
    return None

