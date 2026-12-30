"""ข้อ 8 — 1500/12.5 = 120.

``check`` takes spoon by spoon; k is the 1.5."""
PARAMS = {'k': 1.5}
ANSWER = 120
VARIANTS = [{'k': 2.0}]


def solve(k=1.5):
    return 80 * k


def check(k=1.5):
    left, n = 1000 * k, 0
    while left > 0:
        left, n = left - 12.5, n + 1
    return n

