"""ข้อ 16 — 929 = 37 · 25 + 4.

``check`` subtracts; r is the first remainder."""
PARAMS = {'r': 28}
ANSWER = 4
VARIANTS = [{'r': 30}]


def solve(r=28):
    return (53 * 17 + r) % 37


def check(r=28):
    n = sum([53] * 17) + r
    while n >= 37:
        n -= 37
    return n

