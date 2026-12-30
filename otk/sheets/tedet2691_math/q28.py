"""ข้อ 28 — 63 and 33.

``check`` tries the numbers at the start; m is the 48."""
PARAMS = {'m': 48}
ANSWER = 30
VARIANTS = [{'m': 64}]


def solve(m=48):
    a = b = m
    for turn in range(4):
        if turn % 2 == 0:
            a, b = a // 2, b + a // 2
        else:
            a, b = a + b // 2, b // 2
    return a - b


def check(m=48):
    for a in range(2 * m + 1):
        x, y = a, 2 * m - a
        for _ in range(2):
            x, y = x - y, y + y
            x, y = x + x, y - x
        if x == y == m:
            return a - (2 * m - a)
    return None

