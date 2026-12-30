"""ข้อ 3 — 500 pipes, 62 days and a rest.

``check`` lays pipes day after day; d is the number of pipes in a day."""
PARAMS = {'d': 8}
ANSWER = 63
VARIANTS = [{'d': 9}]


def solve(d=8):
    return -(-(3000 // 6) // d)


def check(d=8):
    days = way = 0
    while way < 3000:
        way += 6 * d
        days += 1
    return days

