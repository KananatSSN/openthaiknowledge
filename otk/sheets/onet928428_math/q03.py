"""ข้อ 3 — 10000 · 1.1 · 0.9 = 9900.

``check`` works with the two steps in whole baht; p is the per cent."""
PARAMS = {'p': 10}
ANSWER = 9900
VARIANTS = [{'p': 20}]


def solve(p=10):
    return 10000 * (10000 - p * p) // 10000


def check(p=10):
    price = 10000 + 10000 * p // 100
    return price - price * p // 100

