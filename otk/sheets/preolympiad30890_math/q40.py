"""ข้อ 40 — ⌊300/19⌋ − ⌊300/24⌋ = 15 − 12 = 3.

``check`` buys glasses until the money runs out."""

PARAMS = {'money': 300, 'a': 19, 'b': 24}
ANSWER = 3
VARIANTS = [{'money': 500}, {'a': 15}, {'money': 250, 'a': 18, 'b': 35}]


def solve(money=300, a=19, b=24):
    return money // a - money // b


def check(money=300, a=19, b=24):
    def glasses(price):
        left, n = money, 0
        while left >= price:
            left, n = left - price, n + 1
        return n

    return glasses(a) - glasses(b)
