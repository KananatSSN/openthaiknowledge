"""ข้อ 2 — The base goes from 8 to 24.

``check`` finds the bases; k is the factor."""
PARAMS = {'k': 3}
ANSWER = 216
VARIANTS = [{'k': 4}]


def solve(k=3):
    return 72 * k


def check(k=3):
    base = 2 * 72 // 18
    return base * k * 18 // 2

