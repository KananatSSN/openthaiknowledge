"""ข้อ 27 — The Wednesdays are 2, 9, 16, 23 and 30.

``check`` goes through all months; g is the number of days from Wednesday to the day asked for."""
PARAMS = {'g': 4}
ANSWER = 27
VARIANTS = [{'g': 5}]


def solve(g=4):
    first = next(d for d in range(1, 8) if sum(x % 2 == 0 for x in range(d, 32, 7)) == 3)
    return max(x for x in range(1, 31) if (x - first - g) % 7 == 0)


def check(g=4):
    found = set()
    for days in (30, 31):
        for shift in range(7):
            week = {d: (d + shift) % 7 for d in range(1, days + 1)}
            if sum(week[d] == 0 and d % 2 == 0 for d in week) == 3:
                found.add(max(d for d in week if week[d] == g))
    assert len(found) == 1
    return found.pop()

