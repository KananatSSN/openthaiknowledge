"""ข้อ 28 — 1 July is a Tuesday and 1 September a Monday. The answer is the option number.

``check`` writes the calendar for each possible year; o lists the options as weekdays (Sunday = 0)."""
PARAMS = {'o': ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5))}
ANSWER = 2
VARIANTS = [{'o': ((1, 2), (0, 1), (2, 3), (3, 4), (4, 5))}]


def solve(o=((0, 1), (1, 2), (2, 3), (3, 4), (4, 5))):
    first = (2 + 31 + 31) % 7
    return o.index((first, (first + 1) % 7)) + 1


def check(o=((0, 1), (1, 2), (2, 3), (3, 4), (4, 5))):
    for one in range(7):                         # the weekday of 1 July
        july = [(one + d) % 7 for d in range(31)]
        if sorted(w for w in range(7) if july.count(w) == 5) == [2, 3, 4]:
            days = [(one + d) % 7 for d in range(31 + 31 + 30)][62:]
            five = tuple(w for w in range(7) if days.count(w) == 5)
            return o.index(five) + 1
    return None

