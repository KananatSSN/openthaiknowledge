"""ข้อ 23 — 11 hours 42 minutes 58 seconds.

``check`` lets the clock run second by second; m is the length of the talk in minutes."""
PARAMS = {'m': 14}
ANSWER = 111
VARIANTS = [{'m': 12}]


def solve(m=14):
    t = (24 - 16 + 3) * 3600 + 28 * 60 + m * 60 + 58
    return t // 3600 + t // 60 % 60 + t % 60


def check(m=14):
    a = b = c = 0
    for _ in range(41280 + 60 * m + 58):
        c += 1
        if c == 60:
            b, c = b + 1, 0
        if b == 60:
            a, b = a + 1, 0
    return a + b + c

