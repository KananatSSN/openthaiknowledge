"""ข้อ 5 — 7:00 in Seoul is 2:00 in Dubai. The answer is the option number.

``check`` goes hour by hour; o lists day and hour."""
PARAMS = {'o': [(8, 2), (8, 13), (9, 2), (9, 8), (9, 13)]}
ANSWER = 3
VARIANTS = [{'o': [(8, 13), (9, 2), (9, 8), (9, 13), (8, 2)]}]


def solve(o=[(8, 2), (8, 13), (9, 2), (9, 8), (9, 13)]):
    return [tuple(x) for x in o].index(divmod(8 * 24 + 22 + 9 - 5, 24)) + 1


def check(o=[(8, 2), (8, 13), (9, 2), (9, 8), (9, 13)]):
    day, hour = 8, 22 - 5
    for _ in range(9):
        hour += 1
        if hour == 24:
            day, hour = day + 1, 0
    return next(k for k, (d, h) in enumerate(o, 1) if d == day and h == hour)

