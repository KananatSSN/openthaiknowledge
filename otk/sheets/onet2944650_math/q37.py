"""ข้อ 37 — m·2m = 10·3m gives m = 15: 45 baht together.

``check`` tries the amounts."""
PARAMS = {'k': 10}
ANSWER = 45
VARIANTS = [{'k': 4}]


def solve(k=10):
    return 3 * (3 * k / 2)


def check(k=10):
    return next(m + 2 * m for m in range(1, 1000) if m * 2 * m == k * (m + 2 * m))
