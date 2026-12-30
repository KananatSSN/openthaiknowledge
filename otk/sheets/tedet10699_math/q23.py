"""ข้อ 23 — 2,080 baht at 16 baht make 130 cups more.

``check`` adds cup by cup; b is the 5,680 baht."""
from fractions import Fraction

PARAMS = {'b': 5680}
ANSWER = 230
VARIANTS = [{'b': 4400}]


def solve(b=5680):
    return 100 + Fraction(b - 1600 - 2000, 20) / Fraction(80, 100)


def check(b=5680):
    cost, cups = 1600, 0
    while cost < b:
        cups += 1
        cost += 20 if cups <= 100 else 16
    return cups if cost == b else None

