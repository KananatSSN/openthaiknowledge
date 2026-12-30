"""ข้อ 12 — 3 + 2½ + 2 minutes.

``check`` lets the time run; t is the time of the train."""
PARAMS = {'t': (2, 30)}
ANSWER = 450
VARIANTS = [{'t': (3, 15)}]


def solve(t=(2, 30)):
    return 60 * (3 + t[0] + 2) + t[1]


def check(t=(2, 30)):
    clock = -3 * 60
    end = t[0] * 60 + t[1] + 2 * 60
    seconds = 0
    while clock < end:
        clock += 1
        seconds += 1
    return seconds

