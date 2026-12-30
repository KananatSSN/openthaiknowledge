"""ข้อ 17 — 13 + 24 + 14.

``check`` goes hour by hour; e is the day and hour of leaving."""
PARAMS = {'e': (27, 14)}
ANSWER = 51
VARIANTS = [{'e': (28, 9)}]


def solve(e=(27, 14)):
    return (e[0] - 25) * 24 + e[1] - 11


def check(e=(27, 14)):
    day, hour, passed = 25, 11, 0
    while (day, hour) != e:
        hour += 1
        passed += 1
        if hour == 24:
            day, hour = day + 1, 0
    return passed

