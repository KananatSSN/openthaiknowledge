"""ข้อ 59 — 60 = 4(2⁴ − 1), so the product telescopes to 4(2⁶⁴ − 1) = 2⁶⁶ − 4.

The product has ``k`` brackets. ``check`` multiplies out."""

PARAMS = {'k': 4}
ANSWER = 2 ** 66 - 4
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 5}]


def solve(k=4):
    return 4 * (2 ** (4 * 2 ** k) - 1)


def check(k=4):
    value, e = 60, 4
    for _ in range(k):
        value, e = value * (2 ** e + 1), 2 * e
    return value
