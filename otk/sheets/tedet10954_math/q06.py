"""ข้อ 6 — Both sides and the two of them.

``check`` walks round the table; k is the number of seats between them."""
PARAMS = {'k': 5}
ANSWER = 12
VARIANTS = [{'k': 7}]


def solve(k=5):
    return 2 * k + 2


def check(k=5):
    return next(n for n in range(2, 99, 2) if n // 2 - 1 == k)

