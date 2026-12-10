"""ข้อ 1.9 — the comets meet every ค.ร.น.(6, 15, 36) = 180 years: พ.ศ. 2746.

The answer is the year. ``check`` steps year by year."""

PARAMS = {'p': (6, 15, 36), 'year': 2566}
ANSWER = 2746
VARIANTS = [{'p': (6, 15, 40)}, {'year': 2600}, {'p': (8, 12, 18)}]


def solve(p=(6, 15, 36), year=2566):
    import math
    return year + math.lcm(*p)


def check(p=(6, 15, 36), year=2566):
    y = year + 1
    while any((y - year) % x for x in p):
        y += 1
    return y
