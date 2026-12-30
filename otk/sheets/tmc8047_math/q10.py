"""ข้อ 10 — 6C = 84 + 1.5C + C gives C = 24, B = 36 and 3B = 108.

``check`` tries the numbers; a is the 84."""
from fractions import Fraction

PARAMS = {'a': 84}
ANSWER = 108
VARIANTS = [{'a': 42}]


def solve(a=84):
    c = a / (6 - 1 - Fraction(3, 2))
    return 3 * c * 3 / 2


def check(a=84):
    for k in range(1, 10 * a):                              # B = 3k, C = 2k
        if 6 * 2 * k == a + 5 * k:
            return 9 * k

