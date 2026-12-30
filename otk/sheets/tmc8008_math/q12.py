"""ข้อ 12 — Only July and August have 31 days each one after the other in the same year; the next month is September.

The answer is the number of the month; ``check`` counts the days of an ordinary year and a leap year; days is the 62."""
PARAMS = {'days': 62}
ANSWER = 9
VARIANTS = [{'days': 60}]


def month(y, m):
    """The weekday of the 1st (Monday 0) and the number of days, counted on from Monday, 1 January 2001."""
    days, last = 0, 0
    for k in range(12 * (y - 2001) + m):
        year, i = 2001 + k // 12, k % 12
        days += last
        last = (31, 29 if year % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[i]
    return days % 7, last


def solve(days=62):
    found = set()
    for feb in (28, 29):
        m = (31, feb, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
        found |= {i + 3 for i in range(10) if m[i] + m[i + 1] == days}
    return found.pop() if len(found) == 1 else tuple(sorted(found))


def check(days=62):
    found = {m + 2 for y in range(2001, 2009) for m in range(1, 11) if month(y, m)[1] + month(y, m + 1)[1] == days}
    return found.pop() if len(found) == 1 else tuple(sorted(found))

