"""ข้อ 12 — 10(2ⁿ − 1) = 5,110 gives 2ⁿ = 512, so the debt is paid in month 9.

``check`` pays month by month."""
import math

PARAMS = {'debt': 5110, 'first': 10}
ANSWER = 9
VARIANTS = [{'debt': 1270}, {'debt': 20460, 'first': 20}, {'debt': 7665, 'first': 15}]


def solve(debt=5110, first=10):
    return round(math.log2(debt / first + 1))


def check(debt=5110, first=10):
    month, pay = 0, first
    while debt > 0:
        month, debt, pay = month + 1, debt - pay, 2 * pay
    assert debt == 0
    return month
