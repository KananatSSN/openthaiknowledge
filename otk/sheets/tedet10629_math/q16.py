"""ข้อ 16 — 43 days later. The answer is the option number.

``check`` goes on day by day; o lists the weekdays, with Sunday 0."""
PARAMS = {'o': [3, 4, 5, 6, 0]}
ANSWER = 5
VARIANTS = [{'o': [4, 5, 6, 0, 3]}]


def solve(o=[3, 4, 5, 6, 0]):
    return o.index((6 + 30 + 13) % 7) + 1


def check(o=[3, 4, 5, 6, 0]):
    day, month, w = 1, 7, 6
    while (day, month) != (13, 8):
        day, w = day + 1, (w + 1) % 7
        if day == 32:
            day, month = 1, month + 1
    return next(k for k, x in enumerate(o, 1) if x == w)

