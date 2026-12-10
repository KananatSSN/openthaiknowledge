"""ข้อ 12 — 3,975 eggs in packs of 15 is 265 packs at 36 baht: 9,540 baht (option 1).

The answer is (items ÷ per pack) × price. ``check`` fills and sells one pack at a time."""

PARAMS = {'items': 3975, 'per': 15, 'price': 36}
ANSWER = 9540
VARIANTS = [{'price': 40}, {'items': 4500}, {'items': 1200, 'per': 12, 'price': 50}]


def solve(items=3975, per=15, price=36):
    q, r = divmod(items, per)
    return q * price if r == 0 else None


def check(items=3975, per=15, price=36):
    left, money = items, 0
    while left >= per:
        left -= per
        money += price
    return money if left == 0 else None
