"""ข้อ 5 — planted on 3 January, two weeks later is 17 January (option 2).

The answer is the day of the month w weeks after day d (staying in a 31-day month). ``check`` turns the calendar day by day."""

PARAMS = {'d': 3, 'weeks': 2}
ANSWER = 17
VARIANTS = [{'d': 10}, {'weeks': 3}, {'d': 1, 'weeks': 4}]


def solve(d=3, weeks=2):
    v = d + 7 * weeks
    return v if v <= 31 else None


def check(d=3, weeks=2):
    day = d
    for _ in range(7 * weeks):
        day += 1
    return day if day <= 31 else None
