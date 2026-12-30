"""ข้อ 4 — Seven days.

``check`` counts day by day; d is the last day in August."""
PARAMS = {'d': 5}
ANSWER = 168
VARIANTS = [{'d': 7}]


def solve(d=5):
    return 24 * (31 - 29 + d)


def check(d=5):
    day, month, hours = 29, 7, 0
    while (day, month) != (d, 8):
        day, hours = day + 1, hours + 24
        if day == 32:
            day, month = 1, 8
    return hours

