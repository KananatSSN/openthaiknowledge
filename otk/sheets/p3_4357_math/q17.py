"""ข้อ 17 — 9,000 − 3 × 1,760 = 3,720 baht (option 4).

The answer is have − k × price. ``check`` pays for one item at a time."""

PARAMS = {'have': 9000, 'k': 3, 'price': 1760}
ANSWER = 3720
VARIANTS = [{'k': 4}, {'price': 1990}, {'have': 2500, 'k': 2, 'price': 875}]


def solve(have=9000, k=3, price=1760):
    return have - k * price


def check(have=9000, k=3, price=1760):
    for _ in range(k):
        have -= price
    return have
