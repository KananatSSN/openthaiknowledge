"""ข้อ 11 — 245 kg in 5-kg bags is 49 bags at 165 baht: 8,085 baht (option 2).

The answer is (items ÷ per pack) × price. ``check`` fills and sells one pack at a time."""

PARAMS = {'items': 245, 'per': 5, 'price': 165}
ANSWER = 8085
VARIANTS = [{'price': 150}, {'items': 300}, {'items': 120, 'per': 4, 'price': 85}]


def solve(items=245, per=5, price=165):
    q, r = divmod(items, per)
    return q * price if r == 0 else None


def check(items=245, per=5, price=165):
    left, money = items, 0
    while left >= per:
        left -= per
        money += price
    return money if left == 0 else None
