"""ข้อ 10 — 12 watts for 24 hours.

``check`` adds machine by machine; a is the figure for the air conditioner."""
PARAMS = {'a': 6}
ANSWER = 288
VARIANTS = [{'a': 5}]


def solve(a=6):
    return 24 * (a + 4 + 2)


def check(a=6):
    return sum(x for x in (a, 4, 2) for hour in range(24))

