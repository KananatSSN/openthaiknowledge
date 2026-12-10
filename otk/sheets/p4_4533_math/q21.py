"""ข้อ 21 — 3,072 cans in crates of 24 is 128 crates at 200 baht: 25,600 baht.

The answer is (items ÷ per pack) × price. ``check`` fills and sells one pack at a time."""

PARAMS = {'items': 3072, 'per': 24, 'price': 200}
ANSWER = 25600
VARIANTS = [{'price': 250}, {'items': 3600}, {'items': 960, 'per': 12, 'price': 150}]


def solve(items=3072, per=24, price=200):
    q, r = divmod(items, per)
    return q * price if r == 0 else None


def check(items=3072, per=24, price=200):
    left, money = items, 0
    while left >= per:
        left -= per
        money += price
    return money if left == 0 else None
