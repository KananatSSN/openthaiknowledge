"""ข้อ 11 — 12 people can have different months of birth, 13 cannot.

``check`` gives out the months one by one; months is the 12."""
PARAMS = {'months': 12}
ANSWER = 13
VARIANTS = [{'months': 7}]


def solve(months=12):
    return months + 1


def check(months=12):
    used, people = set(), 0
    while True:
        people += 1
        free = next((d for d in range(months) if d not in used), None)
        if free is None:
            return people
        used.add(free)

