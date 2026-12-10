"""ข้อ 19 — ค.ร.น.(20, 25, 30) = 300 minutes, so they leave together again at 11:00.

The answer is the time in minutes after midnight. ``check`` steps minute by minute."""

PARAMS = {'gaps': (20, 25, 30), 'start': 360}
ANSWER = 660
VARIANTS = [{'gaps': (20, 25, 40)}, {'start': 420}, {'gaps': (15, 20)}]


def solve(gaps=(20, 25, 30), start=360):
    import math
    return start + math.lcm(*gaps)


def check(gaps=(20, 25, 30), start=360):
    t = 1
    while any(t % g for g in gaps):
        t += 1
    return start + t
