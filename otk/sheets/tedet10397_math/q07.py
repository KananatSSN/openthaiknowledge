"""ข้อ 7 — 7, 12 and 16 mm.

``check`` tries the growth; g is the first growth."""
PARAMS = {'g': 5}
ANSWER = 4
VARIANTS = [{'g': 3}]


def solve(g=5):
    return 16 - (7 + g)


def check(g=5):
    return next(x for x in range(20) if 7 + g + x == 16)

