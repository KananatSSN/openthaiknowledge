"""ข้อ 4 — 2 months 14 days, at 30 days a month, is 74 days (option 4).

The answer is the number of days. ``check`` adds month by month."""

PARAMS = {'months': 2, 'days': 14}
ANSWER = 74
VARIANTS = [{'months': 3}, {'days': 20}, {'months': 5, 'days': 9}]


def solve(months=2, days=14):
    return 30 * months + days


def check(months=2, days=14):
    t = days
    for _ in range(months):
        t += 30
    return t
