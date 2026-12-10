"""ข้อ 20 — 4,500 − (240 × 5) = 3,300 baht left (option 3). The answer is the value of that number sentence. ``check`` spends day by day."""

PARAMS = {'have': 4500, 'daily': 240, 'days': 5}
ANSWER = 3300
VARIANTS = [{'days': 7}, {'daily': 325}, {'have': 1000, 'daily': 75, 'days': 8}]


def solve(have=4500, daily=240, days=5):
    return have - daily * days


def check(have=4500, daily=240, days=5):
    for _ in range(days):
        have -= daily
    return have
