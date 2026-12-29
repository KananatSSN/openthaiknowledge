"""ข้อ 9 — 1,235 − 500 = 735 baht at 7 baht a unit are 105 units, so 205 units in all.

``check`` works out the bill for each number of units."""
from fractions import Fraction

PARAMS = {'bill': 1235, 'flat': 500, 'rate': 7}
ANSWER = 205
VARIANTS = [{'bill': 990}, {'flat': 400, 'bill': 1450}, {'rate': 5}]


def solve(bill=1235, flat=500, rate=7):
    return 100 + Fraction(bill - flat, rate)


def check(bill=1235, flat=500, rate=7):
    units, cost = 100, flat
    while cost < bill:
        units, cost = units + 1, cost + rate
    assert cost == bill
    return units
