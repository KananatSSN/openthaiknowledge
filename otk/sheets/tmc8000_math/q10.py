"""ข้อ 10 — 365 people can have different birthdays, 366 cannot.

``check`` gives out the days one by one; days is the 365."""
PARAMS = {'days': 365}
ANSWER = 366
VARIANTS = [{'days': 12}]


def solve(days=365):
    return days + 1


def check(days=365):
    used, people = set(), 0
    while True:
        people += 1
        free = next((d for d in range(days) if d not in used), None)
        if free is None:
            return people
        used.add(free)
