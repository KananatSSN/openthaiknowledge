"""ข้อ 6 — the 8th alarm is 7 × 45 minutes after 06.30: 11.45.

The answer is (hour, minute). ``check`` steps the clock."""

PARAMS = {'every': 45, 'start': (6, 30), 'k': 8}
ANSWER = (11, 45)
VARIANTS = [{'k': 3}, {'every': 50}, {'start': (7, 15), 'k': 12}]


def solve(every=45, start=(6, 30), k=8):
    m = start[0] * 60 + start[1] + (k - 1) * every
    return ((m // 60) % 24, m % 60)


def check(every=45, start=(6, 30), k=8):
    h, m = start
    for _ in range(k - 1):
        m += every
        while m >= 60:
            m -= 60
            h = (h + 1) % 24
    return (h, m)
