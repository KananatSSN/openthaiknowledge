"""ข้อ 23 — 9 coins of 5 baht and 6 of 2.

``check`` tries the number; b is the money."""
from fractions import Fraction

PARAMS = {'b': 130}
ANSWER = 6
VARIANTS = [{'b': 133}]


def solve(b=130):
    coins, money = 25 - 7 - 3, b - 70 - 3
    return Fraction(5 * coins - money, 3)


def check(b=130):
    good = [y for x in range(26) for y in range(26) if 7 + x + y + 3 == 25 and 70 + 5 * x + 2 * y + 3 == b]
    return good[0] if len(good) == 1 else None

