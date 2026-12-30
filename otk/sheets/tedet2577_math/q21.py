"""ข้อ 21 — (1024 + 256)/5.

``check`` multiplies step by step; k is the 8."""
PARAMS = {'k': 8}
ANSWER = 256
VARIANTS = [{'k': 3}]


def solve(k=8):
    return (1024 + 32 * k) // 5


def check(k=8):
    a = b = 1
    for _ in range(10):
        a *= -2
    for _ in range(5):
        b *= -2
    return (a - b * k) / 5

