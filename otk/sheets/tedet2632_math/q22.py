"""ข้อ 22 — 10 + 10 − 3 = 17 pieces.

``check`` lays the pieces on a line; k is the 3 pieces side by side."""
PARAMS = {'k': 3}
ANSWER = 85
VARIANTS = [{'k': 4}]


def solve(k=3):
    return 5 * (10 + 10 - k)


def check(k=3):
    lower = set(range(10))
    upper = set(range(10 - k, 20 - k))
    return 5 * len(lower | upper)

