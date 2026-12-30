"""ข้อ 9 — The first three weekdays come five times. Friday and Tuesday must both be outside them: Saturday, Sunday, Monday, so the 1st is a Saturday.

The answer is the number of the weekday (Monday 0); ``check`` counts the days of 28 years; days is the length of the month."""
PARAMS = {'days': 31}
ANSWER = 5
VARIANTS = [{'days': 30}]


def month(y, m):
    """The weekday of the 1st (Monday 0) and the number of days, counted on from Monday, 1 January 2001."""
    days, last = 0, 0
    for k in range(12 * (y - 2001) + m):
        year, i = 2001 + k // 12, k % 12
        days += last
        last = (31, 29 if year % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[i]
    return days % 7, last


def solve(days=31):
    extra = days - 28
    found = tuple(d for d in range(7) if (4 in [(d + i) % 7 for i in range(extra)]) == (1 in [(d + i) % 7 for i in range(extra)]))
    return found[0] if len(found) == 1 else found


def check(days=31):
    found = set()
    for y in range(2001, 2029):
        for m in range(1, 13):
            first, n = month(y, m)
            if n == days:
                week = [(first + i) % 7 for i in range(n)]
                if week.count(4) == week.count(1):
                    found.add(first)
    return found.pop() if len(found) == 1 else tuple(sorted(found))

