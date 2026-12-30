"""ข้อ 19 — Mondays 3, 10, 17, 24 and 31. The answer is the option number.

``check`` tries the weekday of the 1st; o lists the weekdays, with Monday 1."""
PARAMS = {'o': [2, 3, 4, 5, 6]}
ANSWER = 1
VARIANTS = [{'o': [3, 4, 5, 6, 2]}]


def solve(o=[2, 3, 4, 5, 6]):
    good = [d for d in range(1, 8) if sum(range(d, 32, 7)) == 85]
    assert len(good) == 1
    return o.index((25 - good[0]) % 7 + 1) + 1


def check(o=[2, 3, 4, 5, 6]):
    for first in range(1, 8):
        week = {d: (first + d - 2) % 7 + 1 for d in range(1, 32)}
        if sum(d for d, w in week.items() if w == 1) == 85:
            return next(k for k, x in enumerate(o, 1) if x == week[25])
    return None

