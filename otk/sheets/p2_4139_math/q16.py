"""ข้อ 16 — 50 − 3 × 6 = 32 baht left (option 2).

The answer is have − k × price. ``check`` pays for one notebook at a time."""

PARAMS = {'have': 50, 'k': 3, 'price': 6}
ANSWER = 32
VARIANTS = [{'k': 5}, {'price': 8}, {'have': 100, 'k': 4, 'price': 15}]


def solve(have=50, k=3, price=6):
    return have - k * price


def check(have=50, k=3, price=6):
    for _ in range(k):
        have -= price
    return have
