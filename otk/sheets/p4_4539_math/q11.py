"""ข้อ 11 — 240 eggs in bags of 6 is 40 bags at 24 baht: 960 baht (option 1).

The answer is (items ÷ per pack) × price. ``check`` fills and sells one pack at a time."""

PARAMS = {'items': 240, 'per': 6, 'price': 24}
ANSWER = 960
VARIANTS = [{'price': 30}, {'items': 300}, {'items': 180, 'per': 10, 'price': 45}]


def solve(items=240, per=6, price=24):
    q, r = divmod(items, per)
    return q * price if r == 0 else None


def check(items=240, per=6, price=24):
    left, money = items, 0
    while left >= per:
        left -= per
        money += price
    return money if left == 0 else None
