"""ข้อ 17 — 4,250 flowers in bags of 50 is 85 bags at 35 baht: 2,975 baht (option 3).

The answer is (items ÷ per pack) × price. ``check`` fills and sells one pack at a time."""

PARAMS = {'items': 4250, 'per': 50, 'price': 35}
ANSWER = 2975
VARIANTS = [{'price': 40}, {'items': 5000}, {'items': 900, 'per': 30, 'price': 25}]


def solve(items=4250, per=50, price=35):
    q, r = divmod(items, per)
    return q * price if r == 0 else None


def check(items=4250, per=50, price=35):
    left, money = items, 0
    while left >= per:
        left -= per
        money += price
    return money if left == 0 else None
