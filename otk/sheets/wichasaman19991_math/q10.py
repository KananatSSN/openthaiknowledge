"""ข้อ 10 — Cabinet 25 holds numbers 24·12 + 1 = 289 to 300, and only 290 is among the options.

``check`` numbers the slots cabinet by cabinet."""

PARAMS = {'cabinet': 25, 'slots': 12}
ANSWER = '290'
VARIANTS = [{'cabinet': 23}, {'cabinet': 24}, {'cabinet': 29, 'slots': 10}]
OPTIONS = (276, 280, 288, 290, 301)


def solve(cabinet=25, slots=12):
    return ', '.join(str(x) for x in OPTIONS if (cabinet - 1) * slots < x <= cabinet * slots) or 'ไม่มี'


def check(cabinet=25, slots=12):
    number, home = 0, {}
    for c in range(1, 41):
        for _ in range(slots):
            number += 1
            home[number] = c
    return ', '.join(str(x) for x in OPTIONS if home.get(x) == cabinet) or 'ไม่มี'
