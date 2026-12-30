"""ข้อ 12 — 31.5/2.25 = 14 bags, 14 · 48.5 = 679.

``check`` fills and sells bag by bag; p is the price."""
PARAMS = {'p': 48.5}
ANSWER = 679
VARIANTS = [{'p': 52.0}]


def solve(p=48.5):
    return 14 * p


def check(p=48.5):
    left, money = 3150, 0
    while left > 0:
        left, money = left - 225, money + p
    return money

