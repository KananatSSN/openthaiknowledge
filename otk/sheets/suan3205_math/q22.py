"""ข้อ 22 — 125 ÷ 3 = 41 remainder 2: 41 coins.

The answer is the coins. ``check`` exchanges coin by coin."""

PARAMS = {'money': 125, 'coin': 3}
ANSWER = 41
VARIANTS = [{'coin': 4}, {'money': 200}, {'money': 50, 'coin': 7}]


def solve(money=125, coin=3):
    return money // coin


def check(money=125, coin=3):
    n = 0
    while money >= coin:
        money -= coin
        n += 1
    return n
