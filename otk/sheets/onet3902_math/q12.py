"""ข้อ 12 — 49.5/2.75 = 18 pencils, 18 · 12.5 = 225.

``check`` buys and sells one by one; p is the 12.50."""
PARAMS = {'p': 12.5}
ANSWER = 225
VARIANTS = [{'p': 7.5}]


def solve(p=12.5):
    return 18 * p


def check(p=12.5):
    left, money = 4950, 0
    while left > 0:
        left, money = left - 275, money + p
    return money

