"""ข้อ 65 — In 11 years the 4 extra parts are 8 years, so the ages are 22 and 14; now 11 + 3 = 14.

``gap`` years apart, ``later`` years on. ``check`` searches ages."""

PARAMS = {'gap': 8, 'later': 11}
ANSWER = 14
VARIANTS = [{'gap': 12}, {'later': 5}, {'gap': 16, 'later': 20}]


def solve(gap=8, later=11):
    return 18 * gap / 4 - 2 * later


def check(gap=8, later=11):
    return next(y + y + gap for y in range(0, 100) if 7 * (y + gap + later) == 11 * (y + later))
