"""ข้อ 9 — 80 shirts cost 200 baht each and 150 shirts 150 baht each: 16,000 + 22,500 = 38,500 baht.

``check`` pays shirt by shirt."""

PARAMS = {'first': 80, 'second': 150}
ANSWER = 38500
VARIANTS = [{'first': 100}, {'second': 90}, {'first': 120, 'second': 101}]


def solve(first=80, second=150):
    return sum((200 if x <= 100 else 150) * x for x in (first, second))


def check(first=80, second=150):
    paid = 0
    for x in (first, second):
        price = 200 - 50 * (x > 100)
        for _ in range(x):
            paid += price
    return paid
