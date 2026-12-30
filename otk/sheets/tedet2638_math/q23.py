"""ข้อ 23 — 734 minutes of day and 706 of night.

``check`` sorts all minutes of the day; e is the 24 minutes after six in the evening."""
PARAMS = {'e': 24}
ANSWER = 28
VARIANTS = [{'e': 40}]


def solve(e=24):
    day = (18 * 60 + e) - (6 * 60 + 10)
    return abs(day - (24 * 60 - day))


def check(e=24):
    light = [6 * 60 + 10 <= m < 18 * 60 + e for m in range(24 * 60)]
    return abs(light.count(True) - light.count(False))

