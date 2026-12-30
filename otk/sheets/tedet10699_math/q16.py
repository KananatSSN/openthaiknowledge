"""ข้อ 16 — 100 baht for 35 kW and 180 baht at 5 baht.

``check`` adds the price of every kilowatt; b is the 288 baht."""
from fractions import Fraction

PARAMS = {'b': 288}
ANSWER = 71
VARIANTS = [{'b': 328}]


def solve(b=288):
    left, used = b - 8, 0
    for size, price in ((15, 2), (10, 3), (10, 4), (65, 5), (50, 6), (250, 7), (10 ** 6, 8)):
        n = min(Fraction(size), Fraction(left, price))
        used += n
        left -= n * price
    return used


def check(b=288):
    bill, k = 8, 0
    while bill < b:
        k += 1
        bill += next(p for top, p in ((15, 2), (25, 3), (35, 4), (100, 5), (150, 6), (400, 7), (10 ** 6, 8)) if k <= top)
    return k if bill == b else None

