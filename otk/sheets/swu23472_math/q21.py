"""ข้อ 21 — every 3 days lands on Monday again after ค.ร.น.(3, 7) = 21 days: 9 + 21 = 30 December.

The answer is the date in December. ``check`` steps through the visits."""

PARAMS = {'start': 9, 'every': 3}
ANSWER = 30
VARIANTS = [{'every': 2}, {'start': 2}, {'every': 4, 'start': 1}]
NOTE = 'Variants stay within December.'


def solve(start=9, every=3):
    import math
    return start + math.lcm(every, 7)


def check(start=9, every=3):
    d = start + every
    while (d - start) % 7:
        d += every
    return d
