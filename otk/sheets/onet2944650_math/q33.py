"""ข้อ 33 — 2^(8/3 + 4/3) − 2 = 16 − 2.

``check`` evaluates the powers."""
PARAMS = {'k': 4}                               # − k^(1/2)
ANSWER = 14
VARIANTS = [{'k': 9}]


def solve(k=4):
    return 2 ** ((8 + 4) // 3) - round(k ** 0.5)


def check(k=4):
    return 2 ** (8 / 3) / 16 ** (-1 / 3) - k ** 0.5
