"""ข้อ 25 — The 31st is a Thursday. The answer is the option number.

``check`` tries the weekday of the 1st; o lists the weekdays, with Monday 1."""
PARAMS = {'o': [1, 2, 3, 4, 5]}
ANSWER = 5
VARIANTS = [{'o': [2, 3, 4, 5, 1]}]


def solve(o=[1, 2, 3, 4, 5]):
    # Thursday 31, so the 18th is 13 days before
    return o.index((4 - 13) % 7) + 1


def check(o=[1, 2, 3, 4, 5]):
    for first in range(7):
        days = [(first + d) % 7 for d in range(31)]
        if days.count(4) == 5 and days.count(5) == 4:
            return next(k for k, x in enumerate(o, 1) if x % 7 == days[17])
    return None

