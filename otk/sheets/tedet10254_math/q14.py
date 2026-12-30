"""ข้อ 14 — 20,443 = 253 · 80 + 203.

``check`` subtracts step by step; r is the remainder."""
PARAMS = {'r': 46}
ANSWER = 283
VARIANTS = [{'r': 50}]


def solve(r=46):
    n = 523 * 39 + r
    return n // 253 + n % 253


def check(r=46):
    n, count = r, 0
    for _ in range(39):
        n += 523
    while n >= 253:
        n -= 253
        count += 1
    return n + count

