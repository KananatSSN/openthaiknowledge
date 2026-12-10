"""ข้อ 17 — 2,690 − 4 × 520 = 610 baht for the trousers (option 4).

The answer is total − k × price. ``check`` pays for the shirts one at a time."""

PARAMS = {'total': 2690, 'k': 4, 'price': 520}
ANSWER = 610
VARIANTS = [{'k': 3}, {'price': 480}, {'total': 1500, 'k': 2, 'price': 450}]


def solve(total=2690, k=4, price=520):
    return total - k * price


def check(total=2690, k=4, price=520):
    for _ in range(k):
        total -= price
    return total
