"""ข้อ 25 — 10 + 2t : 25 + t = 2 : 3 gives t = 5.

``check`` tries the numbers that failed; p is the 35 who passed."""
from fractions import Fraction

PARAMS = {'p': 35}
ANSWER = 50
VARIANTS = [{'p': 70}]


def solve(p=35):
    t = Fraction(p, 7)                           # 3(2t' + 2u) = 2(5t' + u) with p = 7t'
    return p + 3 * t


def check(p=35):
    for total in range(p + 1, 1000):
        if total % 5 == 0:
            boys, girls = 2 * total // 5, 3 * total // 5
            if boys - 2 * p // 7 == 2 * (girls - 5 * p // 7) > 0:
                return total
    return None

