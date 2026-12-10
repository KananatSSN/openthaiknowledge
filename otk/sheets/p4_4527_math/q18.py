"""ข้อ 18 — 5,325 bottles in boxes of 15 is 355 boxes at 270 baht: 95,850 baht (option 4).

The answer is (items ÷ per pack) × price. ``check`` fills and sells one pack at a time."""

PARAMS = {'items': 5325, 'per': 15, 'price': 270}
ANSWER = 95850
VARIANTS = [{'price': 300}, {'items': 4500}, {'items': 2400, 'per': 24, 'price': 180}]


def solve(items=5325, per=15, price=270):
    q, r = divmod(items, per)
    return q * price if r == 0 else None


def check(items=5325, per=15, price=270):
    left, money = items, 0
    while left >= per:
        left -= per
        money += price
    return money if left == 0 else None
