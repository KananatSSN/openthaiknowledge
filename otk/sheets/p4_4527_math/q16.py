"""ข้อ 16 — 250,000 − 12 × 11,900 = 107,200 baht (option 2).

The answer is budget − count × price. ``check`` buys one cabinet at a time."""

PARAMS = {'budget': 250000, 'count': 12, 'price': 11900}
ANSWER = 107200
VARIANTS = [{'count': 15}, {'price': 9900}, {'budget': 80000, 'count': 6, 'price': 7500}]


def solve(budget=250000, count=12, price=11900):
    return budget - count * price


def check(budget=250000, count=12, price=11900):
    for _ in range(count):
        budget -= price
    return budget
