"""ข้อ 2 — 80 boxes for 25 baht: 2000.

``check`` fills and sells box by box; n is the 1200."""
PARAMS = {'n': 1200}
ANSWER = 2000
VARIANTS = [{'n': 1500}]


def solve(n=1200):
    return n // 15 * 25


def check(n=1200):
    money = 0
    while n >= 15:
        n, money = n - 15, money + 25
    return money

