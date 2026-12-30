"""ข้อ 15 — Four weeks and a day after a Tuesday. The answer is the option number.

``check`` walks day by day; o lists the weekdays, Sunday being 0."""
PARAMS = {'o': [1, 2, 3, 4, 5]}
ANSWER = 3
VARIANTS = [{'o': [2, 3, 4, 5, 1]}]


def solve(o=[1, 2, 3, 4, 5]):
    return o.index((2 + 29) % 7) + 1


def check(o=[1, 2, 3, 4, 5]):
    month, day, w = 9, 1, 2
    while (month, day) != (10, 15):
        day, w = day + 1, (w + 1) % 7
        if day == 30:
            month, day = 10, 1
    return next(k for k, x in enumerate(o, 1) if x == w)

