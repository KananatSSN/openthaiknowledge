"""ข้อ 7 — a + b = 55 in the ratio 8 : 3 gives a = 40.

``check`` tries the bar heights; n is the 250 accidents."""
from fractions import Fraction

PARAMS = {'n': 250}
ANSWER = 16
VARIANTS = [{'n': 360}]


def solve(n=250):
    return Fraction(100 * 8 * (n - 195), 11 * n)


def check(n=250):
    for b in range(3, 300, 3):
        a = 8 * b // 3
        if 59 + 59 + 48 + a + 17 + b + 12 == n:
            return Fraction(a, n) * 100
    return None

