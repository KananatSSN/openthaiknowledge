"""ข้อ 7 — 8:30 to 13:15 are 285 minutes; 285 − 250 = 35.

``check`` goes minute by minute; a is the 122."""
PARAMS = {'a': 122}
ANSWER = 35
VARIANTS = [{'a': 112}]


def solve(a=122):
    return 285 - a - 128


def check(a=122):
    t = 8 * 60 + 30 + a
    stop = 0
    while t + 128 != 13 * 60 + 15:
        t, stop = t + 1, stop + 1
    return stop

