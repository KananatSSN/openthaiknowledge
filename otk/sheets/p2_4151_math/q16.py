"""ข้อ 16 — 3 shirts at 95 baht are 285 baht; 500 − 285 = 215 baht change (option 1).

The answer is paid − k × price. ``check`` pays for one shirt at a time."""

PARAMS = {'paid': 500, 'k': 3, 'price': 95}
ANSWER = 215
VARIANTS = [{'k': 4}, {'price': 120}, {'paid': 100, 'k': 2, 'price': 35}]


def solve(paid=500, k=3, price=95):
    return paid - k * price


def check(paid=500, k=3, price=95):
    for _ in range(k):
        paid -= price
    return paid
