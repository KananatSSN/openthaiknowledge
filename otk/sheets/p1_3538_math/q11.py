"""ข้อ 11 — 2 oranges for 10 baht: 30 baht buys 3 lots, 6 oranges (option 3).

The answer is the most oranges the money buys. ``check`` buys a lot at a time."""

PARAMS = {'per': 2, 'price': 10, 'money': 30}
ANSWER = 6
VARIANTS = [{'money': 40}, {'per': 3}, {'per': 4, 'price': 15, 'money': 50}]


def solve(per=2, price=10, money=30):
    return money // price * per


def check(per=2, price=10, money=30):
    k = 0
    while money >= price:
        money -= price
        k += per
    return k
