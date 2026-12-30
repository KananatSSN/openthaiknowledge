"""ข้อ 7 — 3, 10, 17 and 24.

``check`` writes the days; f is the date of a Sunday."""
PARAMS = {'f': 5}
ANSWER = 24
VARIANTS = [{'f': 3}]


def solve(f=5):
    return max(d for d in range(1, 31) if (d - f) % 7 == 5)


def check(f=5):
    week = 'SMTWHFA'
    d, last = f, None
    while d > 7:
        d -= 7
    place = (1 - d) % 7
    for day in range(1, 31):
        if week[place] == 'F':
            last = day
        place = (place + 1) % 7
    return last

