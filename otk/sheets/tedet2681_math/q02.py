"""ข้อ 2 — 30 · 4 + 8.

``check`` tests the numbers from 100 on; r is the remainder."""
PARAMS = {'r': 8}
ANSWER = 128
VARIANTS = [{'r': 4}]


def solve(r=8):
    n = 30 + r
    while n < 100:
        n += 30
    return n


def check(r=8):
    return next(n for n in range(100, 1000) if n % 10 == r and n % 15 == r)

