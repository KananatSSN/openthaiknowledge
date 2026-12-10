"""ข้อ 1.10 — 5,655 + 9,990 + 16,450 = 32,095 baht.

The answer is the air conditioner's price. ``check`` adds item by item."""

PARAMS = {'items': (5655, 9990), 'more': 16450}
ANSWER = 32095
VARIANTS = [{'more': 10000}, {'items': (5000, 10000)}, {'items': (1, 2, 3), 'more': 4}]


def solve(items=(5655, 9990), more=16450):
    return sum(items) + more


def check(items=(5655, 9990), more=16450):
    t = more
    for x in items:
        t += x
    return t
