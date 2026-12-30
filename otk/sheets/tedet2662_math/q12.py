"""ข้อ 12 — 24 + 7.

``check`` goes hour by hour; e is the 16 o'clock."""
PARAMS = {'e': 16}
ANSWER = 31
VARIANTS = [{'e': 18}]


def solve(e=16):
    return 24 + e - 9


def check(e=16):
    day, clock, hours = 0, 9, 0
    while (day, clock) != (1, e):
        clock += 1
        hours += 1
        if clock == 24:
            day, clock = 1, 0
    return hours

