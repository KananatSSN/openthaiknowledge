"""ข้อ 21 — 29 steps of 5 back.

``check`` walks back; k is the place asked for."""
PARAMS = {'k': 21}
ANSWER = 119
VARIANTS = [{'k': 24}]


def solve(k=21):
    return 264 - 5 * (50 - k)


def check(k=21):
    x, at = 264, 50
    while at > k:
        x, at = x - 5, at - 1
    return x

