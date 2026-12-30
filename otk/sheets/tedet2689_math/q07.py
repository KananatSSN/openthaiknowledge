"""ข้อ 7 — 6,000 − 5,450.

``check`` pays one after the other; t is the price of the television."""
PARAMS = {'t': 3490}
ANSWER = 550
VARIANTS = [{'t': 3290}]


def solve(t=3490):
    return 6000 - (t + 1960)


def check(t=3490):
    left = 6000
    for price in (t, 1960):
        left -= price
    return left

