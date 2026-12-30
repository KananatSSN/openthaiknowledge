"""ข้อ 20 — 64 packs for 9,280 baht and 22 for 9,460.

``check`` buys until there is enough; n is the number of girls."""
PARAMS = {'n': 315}
ANSWER = 180
VARIANTS = [{'n': 330}]


def solve(n=315):
    p = 320 + n
    return abs(-(-p // 10) * 145 - -(-p // 30) * 430)


def check(n=315):
    cost = []
    for size, price in ((10, 145), (30, 430)):
        pens = money = 0
        while pens < 320 + n:
            pens += size
            money += price
        cost.append(money)
    return max(cost) - min(cost)

