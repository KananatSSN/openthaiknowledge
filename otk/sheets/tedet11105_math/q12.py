"""ข้อ 12 — 14:03:45 and 14:11:40.

``check`` compares the mornings and the evenings; s is the seconds of sunrise in city A."""
PARAMS = {'s': 35}
ANSWER = 475
VARIANTS = [{'s': 25}]


def solve(s=35):
    day_a = (19 * 3600 + 52 * 60 + 20) - (5 * 3600 + 48 * 60 + s)
    day_b = (20 * 3600 + 16 * 60) - (6 * 3600 + 4 * 60 + 20)
    return day_b - day_a


def check(s=35):
    later_down = 23 * 60 + 40
    later_up = (64 - 48) * 60 + 20 - s
    return later_down - later_up

