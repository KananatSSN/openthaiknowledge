"""ข้อ 22 — 648 brownies in boxes of 8 is 81 boxes at 80 baht: 6,480 baht.

The answer is (items ÷ per pack) × price. ``check`` fills and sells one pack at a time."""

PARAMS = {'items': 648, 'per': 8, 'price': 80}
ANSWER = 6480
VARIANTS = [{'price': 95}, {'items': 720}, {'items': 300, 'per': 6, 'price': 45}]


def solve(items=648, per=8, price=80):
    q, r = divmod(items, per)
    return q * price if r == 0 else None


def check(items=648, per=8, price=80):
    left, money = items, 0
    while left >= per:
        left -= per
        money += price
    return money if left == 0 else None
