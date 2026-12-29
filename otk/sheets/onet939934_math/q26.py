"""ข้อ 26 — 20 + 25 + … + 50 = 7·35.

``check`` adds the days."""
PARAMS = {'days': 7}
ANSWER = 245
VARIANTS = [{'days': 6}]


def solve(days=7):
    return days * (2 * 20 + (days - 1) * 5) // 2


def check(days=7):
    total, today = 0, 20
    for _ in range(days):
        total, today = total + today, today + 5
    return total
