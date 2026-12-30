"""ข้อ 22 — (40 + 5k) : (30 + 3k) = 3 : 2 gives k = 10.

``check`` tries every total; p is the 70 who passed."""
from fractions import Fraction

PARAMS = {'p': 70}
ANSWER = 150
VARIANTS = [{'p': 105}]


def solve(p=70):
    k = Fraction(p, 7)
    return p + 8 * k


def check(p=70):
    for total in range(p + 5, 1000, 5):
        boys, girls = 3 * total // 5 - 4 * p // 7, 2 * total // 5 - 3 * p // 7
        if boys > 0 and girls > 0 and 3 * boys == 5 * girls:
            return total
    return None

