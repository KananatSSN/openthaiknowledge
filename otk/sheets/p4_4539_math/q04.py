"""ข้อ 4 — 2 h 20 min = 140 minutes for 4 torches is 35 minutes each (option 2).

The answer is the average in minutes. ``check`` shares the minutes out one round at a time."""

PARAMS = {'h': 2, 'm': 20, 'k': 4}
ANSWER = 35
VARIANTS = [{'m': 40}, {'k': 5}, {'h': 1, 'm': 30, 'k': 6}]


def solve(h=2, m=20, k=4):
    q, r = divmod(60 * h + m, k)
    return q if r == 0 else (60 * h + m) / k


def check(h=2, m=20, k=4):
    left, each = 60 * h + m, 0
    while left >= k:
        left -= k
        each += 1
    return each
